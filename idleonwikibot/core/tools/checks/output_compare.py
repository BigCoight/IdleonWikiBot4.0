"""Build one commit's export and data pages beside another's and say where they differ.

A restructure (a move, a split, a rename) is proven by identical output: the newest
build's exported repositories and every ``wiki-data`` page byte-for-byte the same
before and after. Each side is built in a detached worktree of its own under the
scratch folder, so nothing is written into the main checkout's ``generated/``:
the worktree's own ``generated/`` holds a copy of the build's sections and of the
exported files the export does not rebuild (the logic, the images and the picture
index), and the export and the data pages are written there.

A side's output is kept under ``<scratch>/<commit>/`` and reused by a later
compare against the same commit and build.
"""

from __future__ import annotations

import filecmp
import json
import os
import shutil
import subprocess
import sys
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.paths import MAIN_CHECKOUT, REPO_ROOT

#: The folders of one build's export a compare covers: the repositories, their
#: lists and the data pages.
COMPARED = ("repo", "list", "wiki")

#: What a side's worktree is seeded with from the main checkout's export: what
#: the pages read and the export does not write.
SEEDED = ("logic", "images", "pictures.json", "sources.json")

#: Keys of ``wiki/_reads.json`` that record where the code is and what it hashes
#: to. A restructure moves and edits code, so these differ on an identical output.
CODE_KEYS = frozenset({"framework", "overrides", "hashes", "modules", "repository_modules"})

#: Each build step's output, kept beside a side's export.
STEPS = "_steps.txt"

#: Where the outputs are kept by default.
SCRATCH = MAIN_CHECKOUT / "generated" / "compare"


@dataclass
class Difference:
    """What two built outputs disagree on, by path under the build's export."""

    only_before: list[str] = field(default_factory=list)
    only_after: list[str] = field(default_factory=list)
    changed: list[str] = field(default_factory=list)

    def __bool__(self) -> bool:
        return bool(self.only_before or self.only_after or self.changed)

    def lines(self, limit: int = 40) -> list[str]:
        out = [f"  only before  {one}" for one in self.only_before[:limit]]
        out += [f"  only after   {one}" for one in self.only_after[:limit]]
        out += [f"  changed      {one}" for one in self.changed[:limit]]
        return out


def resolve(commit: str, checkout: Path = REPO_ROOT) -> str:
    """The full hash of ``commit`` (a branch, tag or hash), as the checkout running this names it."""
    return _git(checkout, "rev-parse", "--verify", f"{commit}^{{commit}}").strip()


def built(commit: str, version: str, scratch: Path = SCRATCH, facts: bool = False) -> Path:
    """The export of ``version`` built by ``commit``: ``<scratch>/<hash>/<version>``, built when absent.

    With ``facts`` the build's code facts are reread by the commit's code first, kept apart as
    ``<version>-facts``.

    Raises:
        RuntimeError: When a step of the build fails; its output is in the message.
    """
    sha = resolve(commit)
    out = scratch / sha / (f"{version}-facts" if facts else version)
    if (out / "wiki" / "_pages.json").is_file():
        return out
    for left in (scratch / sha).glob("tree-*"):
        _discard(left)
    tree = scratch / sha / f"tree-{os.getpid()}"
    _git(MAIN_CHECKOUT, "worktree", "add", "--detach", str(tree), sha)
    try:
        _seed(tree / "generated", version)
        said = [_run(tree, "extract", "--version", version, "--facts-only")] if facts else []
        said.append(_run(tree, "export", "--version", version, "--no-typescript", "--no-cache", strict=True))
        said.append(_run(tree, "wiki-data", "--version", version))
        exported = tree / "generated" / "exported" / version
        if out.exists():
            shutil.rmtree(out)
        for name in COMPARED:
            shutil.copytree(exported / name, out / name)
        (out / STEPS).write_text("\n\n".join(said), encoding="utf-8")
    finally:
        _discard(tree)
    return out


def _discard(tree: Path) -> None:
    """Remove a side's worktree: its folder deleted, then its registration pruned.

    Only a worktree this module made is passed here, so deleting what git does not track is safe.

    Raises:
        RuntimeError: When the folder could not be deleted (a process still holds it).
    """
    _git(MAIN_CHECKOUT, "worktree", "unlock", str(tree), check=False)
    shutil.rmtree(tree, ignore_errors=True)
    if tree.exists():
        raise RuntimeError(f"{tree} could not be deleted; close what holds it and run again")
    _git(MAIN_CHECKOUT, "worktree", "prune")


def compare(before: Path, after: Path) -> Difference:
    """Every file under one output and not the other, and every file whose content differs."""
    ours, theirs = set(_files(before)), set(_files(after))
    found = Difference(sorted(ours - theirs), sorted(theirs - ours))
    for one in sorted(ours & theirs):
        if not _same(before / one, after / one):
            found.changed.append(one)
    return found


def _same(one: Path, other: Path) -> bool:
    if one.name == "_reads.json":
        return _without_code(one) == _without_code(other)
    return filecmp.cmp(one, other, shallow=False)


def _without_code(path: Path) -> dict[str, object]:
    held = json.loads(path.read_text(encoding="utf-8"))
    return {key: value for key, value in held.items() if key not in CODE_KEYS}


def _files(root: Path) -> Iterator[str]:
    for path in root.rglob("*"):
        if path.is_file() and path.name != STEPS:
            yield path.relative_to(root).as_posix()


def _seed(generated: Path, version: str) -> None:
    """Copy the build's sections and the exported files nothing here rebuilds into a worktree."""
    source = MAIN_CHECKOUT / "generated"
    shutil.copytree(source / "sections" / version, generated / "sections" / version)
    for name in SEEDED:
        held = source / "exported" / version / name
        target = generated / "exported" / version / name
        if held.is_dir():
            shutil.copytree(held, target)
        elif held.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(held, target)


def _run(tree: Path, *command: str, strict: bool = False) -> str:
    """Run one step in ``tree`` and give its output. A step may exit 1 for what it reports (a refused
    page, a fact that failed), which the kept output says; ``strict`` refuses that too.

    Raises:
        RuntimeError: When the step fails.
    """
    done = subprocess.run([sys.executable, "-m", "idleonwikibot", *command], cwd=tree,
                          capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    if done.returncode not in ((0,) if strict else (0, 1)):
        raise RuntimeError(f"{' '.join(command)} exited {done.returncode}:\n{done.stdout[-4000:]}{done.stderr[-4000:]}")
    return f"$ {' '.join(command)}  (exit {done.returncode})\n{done.stdout[-20000:]}{done.stderr[-4000:]}"


def _git(checkout: Path, *command: str, check: bool = True) -> str:
    done = subprocess.run(["git", "-C", str(checkout), *command], capture_output=True, text=True, check=False)
    if done.returncode and check:
        raise RuntimeError(f"git {' '.join(command)}: {done.stderr.strip()}")
    return done.stdout
