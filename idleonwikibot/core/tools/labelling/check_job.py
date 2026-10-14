"""Check a label save as the app's job: each step a stage, each result printed as it ends.

``python -m idleonwikibot.core.tools.labelling.check_job --repository R --label L
--sections-root S --archive-root A [--test T] FILE...`` runs :func:`check.steps`
over the files a save wrote. Every step runs whether or not an earlier one
failed, and the exit code is 1 when any failed, so the job ends ``failed`` and
says which.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from idleonwikibot.core.cli import progress
from idleonwikibot.core.tools.labelling import check


def argv(
    python: list[Path],
    test: Path | None,
    repository: str,
    label: str,
    sections_root: Path,
    archive_root: Path,
) -> list[str]:
    """The argv that checks one save, for the job runner."""
    return [
        sys.executable, "-m", "idleonwikibot.core.tools.labelling.check_job",
        "--repository", repository, "--label", label,
        "--sections-root", str(sections_root), "--archive-root", str(archive_root),
        *(["--test", str(test)] if test is not None else []),
        *(str(path) for path in python),
    ]


def main(arguments: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="check_job")
    parser.add_argument("--repository", required=True)
    parser.add_argument("--label", required=True)
    parser.add_argument("--sections-root", type=Path, required=True)
    parser.add_argument("--archive-root", type=Path, required=True)
    parser.add_argument("--test", type=Path)
    parser.add_argument("files", nargs="*", type=Path)
    args = parser.parse_args(arguments)
    progress.stages(*(one for one in check.STEPS if args.test is not None or one != "test"))
    failed = []
    for step in check.steps(
        args.files, args.test, args.repository, args.label,
        args.sections_root, args.archive_root, progress=progress.stage,
    ):
        print(f"{'PASS' if step.ok else 'FAIL'} {step.name}: {step.command}", flush=True)
        if step.output:
            print(step.output, flush=True)
        if not step.ok:
            failed.append(step.name)
    print(f"failed: {', '.join(failed)}" if failed else "every step passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
