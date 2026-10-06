"""Check a save with the code now on disk: lint, types, the test, the real export.

Run after the files are written, each step in its own process, because the
process that served the screen still holds the classes it imported before the
save. The steps are the gate a person would type -- ``ruff``, ``mypy`` over the
written files and every file listed as reading a renamed field, ``pytest`` on
the new test -- then an ``export --only`` of the one repository into a
temporary directory, and the wiki data pages of the subjects that read it.

Run as a module, it prints those data pages: ``python -m
idleonwikibot.core.tools.labelling.check <Repository> <label> <sections-root>``.
"""

from __future__ import annotations

import inspect
import json
import subprocess
import sys
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.paths import REPO_ROOT

#: How much of a step's output the page shows, from the end.
OUTPUT_SHOWN = 6000


@dataclass(frozen=True, slots=True)
class Step:
    """One command, what it printed, and whether it passed."""

    name: str
    command: str
    ok: bool
    output: str


def _run(name: str, arguments: list[str]) -> Step:
    done = subprocess.run(  # noqa: S603 - our own interpreter and our own arguments
        [sys.executable, *arguments],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    output = (done.stdout + done.stderr).strip()
    return Step(name, " ".join(["python", *arguments]), done.returncode == 0, output[-OUTPUT_SHOWN:])


def check(
    python: list[Path],
    test: Path | None,
    repository: str,
    label: str,
    sections_root: Path,
    archive_root: Path,
) -> list[Step]:
    """Every step, in order; a step runs whether or not an earlier one failed."""
    files = [str(path) for path in python if path.suffix == ".py"]
    steps = [
        _run("ruff", ["-m", "ruff", "check", *files]),
        _run("mypy", ["-m", "mypy", *files]),
    ]
    if test is not None:
        steps.append(_run("test", ["-m", "pytest", "-q", "-n0", str(test)]))
    with tempfile.TemporaryDirectory() as scratch:
        exported = _run(
            "export",
            [
                "-m", "idleonwikibot", "export", "--version", label, "--only", repository,
                "--no-typescript", "--exported-root", scratch,
                "--sections-root", str(sections_root), "--archive-root", str(archive_root),
            ],
        )
        written = sorted(Path(scratch).rglob(f"repo/**/{repository}.json"))
        shown = written[0].read_text(encoding="utf-8")[:OUTPUT_SHOWN] if written else ""
        steps.append(
            Step(exported.name, exported.command, exported.ok and bool(written),
                 f"{exported.output}\n\n{shown}".strip())
        )
    steps.append(
        _run(
            "wiki data",
            ["-m", "idleonwikibot.core.tools.labelling.check", repository, label, str(sections_root)],
        )
    )
    return steps


def readers(repository: str) -> list[Callable[..., Any]]:
    """The wiki data-page builders whose module names the repository."""
    from idleonwikibot.core.wiki.data_pages import BUILDERS

    found = []
    for build in BUILDERS:
        module = inspect.getmodule(build)
        if module is not None and repository in inspect.getsource(module):
            found.append(build)
    return found


def _print_pages(repository: str, label: str, sections_root: Path) -> int:
    """Print each data page a subject reading the repository builds."""
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.repos.version import Version

    builders = readers(repository)
    if not builders:
        print(f"No wiki subject reads {repository}.")
        return 0
    source = Source.for_version(Version(label, sections_root))
    for build in builders:
        page = build(source, label)
        print(f"== {page.title}")
        print(json.dumps(json.loads(page.text), ensure_ascii=False, indent=1)[:OUTPUT_SHOWN])
    return 0


if __name__ == "__main__":
    sys.exit(_print_pages(sys.argv[1], sys.argv[2], Path(sys.argv[3])))


__all__ = ["Step", "check", "readers"]
