"""Build one commit's export and data pages beside another's and say where they differ.

A restructure (a move, a split, a rename) is proven by identical output: the newest
build's exported repositories and every ``wiki-data`` page byte-for-byte the same
before and after. Each side is built in a detached worktree of its own under the
scratch folder, so nothing is written into the main checkout's ``generated/``:
the worktree's own ``generated/`` (named to it by ``IDLEON_GENERATED``) holds a copy of the build's sections and of the
exported files the export does not rebuild (the logic, the images and the picture
index), and the export and the data pages are written there.

A side's output is kept under ``<scratch>/<commit>/`` and reused by a later
compare against the same commit and build.

**Fast by default where it can be.** The build's code facts are taken from their histories
(``facts-history``) wherever a history is of the commit's declaration, so the bundle is parsed
only for a fact whose declaration changed. A compare of one subject builds that subject's pages
alone, skipping the export: its pages are built from the same sections and repositories either way.
"""

from __future__ import annotations

import filecmp
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.extract.fact_history import VALUE_PARTS
from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.store.fingerprint import code_digest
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
SCRATCH = paths.SHARED_GENERATED_ROOT / "compare"

#: Where the facts' histories are read from: the main checkout's, which ``facts-history`` writes.
HISTORIES = paths.SHARED_GENERATED_ROOT / "facts" / "history"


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


def built(commit: str, version: str, scratch: Path = SCRATCH, facts: bool = False, subject: str | None = None) -> Path:
    """The export of ``version`` built by ``commit``: ``<scratch>/<hash>/<version>``, built when absent.

    With ``facts`` the build's code facts are those the commit's declarations read, from their
    histories where they hold them, kept apart as ``<version>-facts``. With ``subject`` only the
    pages whose title names it are built, and no export (``<version>[-facts]-<subject>``).

    Raises:
        RuntimeError: When a step of the build fails; its output is in the message.
    """
    sha = resolve(commit)
    name = f"{version}-facts" if facts else version
    out = scratch / sha / (f"{name}-{subject.replace(' ', '_')}" if subject else name)
    if (out / "wiki" / "_pages.json").is_file():
        return out
    for left in (scratch / sha).glob("tree-*"):
        _discard(left)
    tree = scratch / sha / f"tree-{os.getpid()}"
    _checkout(tree, sha)
    try:
        _seed(_generated(tree), version)
        said = [_facts(tree, version, scratch)] if facts else []
        if subject is None:
            said.append(_run(tree, "export", "--version", version, "--no-typescript", "--no-cache",
                             "--archive-root", str(ARCHIVE), strict=True))
        said.append(_run(tree, "wiki-data", "--version", version, "--archive-root", str(ARCHIVE),
                         *(("--only", subject) if subject else ())))
        exported = _generated(tree) / "exported" / version
        if out.exists():
            shutil.rmtree(out)
        for folder in ("wiki",) if subject else COMPARED:
            shutil.copytree(exported / folder, out / folder)
        (out / STEPS).write_text("\n\n".join(said), encoding="utf-8")
    finally:
        _discard(tree)
    return out


def _facts(tree: Path, version: str, scratch: Path) -> str:
    """The build's code facts as the commit in ``tree`` declares them.

    Kept per build under the digest of the code that decides a fact's value (``VALUE_PARTS``):
    a commit whose facts code another compare already read takes its facts as they are. Otherwise
    they are taken from their histories, the bundle read for the rest; a commit older than
    ``--from-history`` reads them all from the bundle. Facts from an extract that did not exit 0
    serve this compare only and are not kept.
    """
    section = _generated(tree) / "sections" / version / f"{FACTS_SECTION}.json"
    kept = scratch / "facts" / version / code_digest(tree / "idleonwikibot", VALUE_PARTS) / section.name
    if kept.is_file():
        shutil.copy2(kept, section)
        return f"$ facts kept for this facts code: {kept}"
    try:
        said = _run(tree, "extract", "--version", version, "--facts-only", "--from-history", str(HISTORIES),
                    "--archive-root", str(ARCHIVE))
    except RuntimeError as error:
        if "--from-history" not in str(error):
            raise
        said = _run(tree, "extract", "--version", version, "--facts-only", "--archive-root", str(ARCHIVE))
    if _clean(said):
        kept.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(section, kept)
    return said


def _clean(said: str) -> bool:
    """Whether a step's output (as ``_run`` heads it) says the step exited 0."""
    return "  (exit 0, " in said.splitlines()[0]


#: The archive the steps read builds from: the main checkout's. A side's worktree leaves it out,
#: three and a half gigabytes of bundles no step writes.
ARCHIVE = MAIN_CHECKOUT / "archive"
NOT_CHECKED_OUT = ("/archive/", "/archive-server/")


def _checkout(tree: Path, sha: str) -> None:
    """A worktree of ``sha`` at ``tree`` with everything but the archives checked out."""
    _git(MAIN_CHECKOUT, "worktree", "add", "--no-checkout", "--detach", str(tree), sha)
    _git(tree, "sparse-checkout", "set", "--no-cone", "/*", *(f"!{one}" for one in NOT_CHECKED_OUT))
    _git(tree, "checkout", "--quiet", sha)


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


def built_both(before: str, after: str, version: str, scratch: Path = SCRATCH, facts: bool = False,
               subject: str | None = None) -> tuple[Path, Path]:
    """:func:`built` for both commits, the two building at once."""
    with ThreadPoolExecutor(max_workers=2) as pool:
        sides = [pool.submit(built, commit, version, scratch, facts, subject) for commit in (before, after)]
        return sides[0].result(), sides[1].result()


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
    source = paths.SHARED_GENERATED_ROOT
    shutil.copytree(source / "sections" / version, generated / "sections" / version)
    for name in SEEDED:
        held = source / "exported" / version / name
        target = generated / "exported" / version / name
        if held.is_dir():
            # Linked, not copied: no step writes them, and the images alone are a hundred megabytes.
            shutil.copytree(held, target, copy_function=_linked)
        elif held.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(held, target)


def _linked(source: str, target: str) -> None:
    """A hard link to ``source``, or a copy where the two folders cannot share one."""
    try:
        os.link(source, target)
    except OSError:
        shutil.copy2(source, target)


def _generated(tree: Path) -> Path:
    """A side's own generated folder: inside its scratch worktree, where its steps read and write."""
    return tree / paths.GENERATED_FOLDER


def _run(tree: Path, *command: str, strict: bool = False) -> str:
    """Run one step in ``tree`` and give its output. A step may exit 1 for what it reports (a refused
    page, a fact that failed), which the kept output says; ``strict`` refuses that too.

    Raises:
        RuntimeError: When the step fails.
    """
    started = time.monotonic()
    environ = {**os.environ, paths.GENERATED_VAR: str(_generated(tree))}
    done = subprocess.run([sys.executable, "-m", "idleonwikibot", *command], cwd=tree, env=environ,
                          capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    took = time.monotonic() - started
    print(f"  {command[0]:<10} {took:6.1f}s  {tree.parent.name}", flush=True)
    if done.returncode not in ((0,) if strict else (0, 1)):
        raise RuntimeError(f"{' '.join(command)} exited {done.returncode}:\n{done.stdout[-4000:]}{done.stderr[-4000:]}")
    return f"$ {' '.join(command)}  (exit {done.returncode}, {took:.1f}s)\n{done.stdout[-20000:]}{done.stderr[-4000:]}"


#: Two sides build at once; their worktrees are added and pruned one at a time.
GIT_LOCK = threading.Lock()


def _git(checkout: Path, *command: str, check: bool = True) -> str:
    with GIT_LOCK:
        done = subprocess.run(["git", "-C", str(checkout), *command], capture_output=True, text=True, check=False)
    if done.returncode and check:
        raise RuntimeError(f"git {' '.join(command)}: {done.stderr.strip()}")
    return done.stdout
