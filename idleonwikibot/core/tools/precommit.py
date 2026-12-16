"""The commit gate: ruff and mypy on the staged Python files, then the guard suite.

The commit runs the guards that refuse a file gaining a case; the ``lists`` guards (they only ask for a list or a
limit to be lowered or a generated page rewritten) and the ``scan`` guards (whole-package rules no one file's
change shows: a view's readers, every declaration, repeated reasons, ratchet limits, the CLI's imports) run in
``guards``, ``check`` and the workflow, so the commit stays under 30 seconds.

The guard suite is the test files that carry ``pytest.mark.guard``, named on the
command line: ``-m guard`` alone collects all 400-odd test files in every worker,
which costs more than the checks do.

``.githooks/pre-commit`` calls :func:`run`; ``install`` points the repository's
hooks folder at ``.githooks`` (one command, once per clone). Every commit goes
through it, the master's own included; a refused commit names the check.
"""

from __future__ import annotations

import subprocess
import sys

from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.paths import REPO_ROOT

HOOKS_FOLDER = ".githooks"
#: The guard suite's workers on a commit: its slow guards are separate whole-package scans, and past three
#: the workers' start costs more than they share out (measured: 32 s alone, 19 s on three, 21 s on four).
COMMIT_WORKERS = bot_parameter(3, why="the guard suite's workers on a commit: three measured fastest")


def _git(*args: str) -> str:
    done = subprocess.run(["git", *args], cwd=REPO_ROOT, capture_output=True, text=True, check=True)
    return done.stdout


def merging() -> bool:
    """A merge commit stages every file the other side changed; those passed on their branch."""
    return (REPO_ROOT / _git("rev-parse", "--git-path", "MERGE_HEAD").strip()).is_file()


def staged_python() -> list[str]:
    if merging():
        return []
    names = _git("diff", "--cached", "--name-only", "--diff-filter=ACM").splitlines()
    return [name for name in names if name.endswith(".py") and (REPO_ROOT / name).is_file()]


def guard_files() -> list[str]:
    """The guard suite's test files: those marked ``guard``."""
    return sorted(p.relative_to(REPO_ROOT).as_posix() for p in (REPO_ROOT / "tests").glob("test_*.py")
                  if "pytest.mark.guard" in p.read_text(encoding="utf-8"))


def guard_command(every: bool = True) -> list[str]:
    """The pytest arguments that run the guard suite: its marker and its files; the commit's (``every``
    False) without the ``lists`` and ``scan`` guards."""
    workers = "-n0" if every else f"-n{COMMIT_WORKERS}"
    return ["pytest", "-q", workers, "-m", "guard" if every else "guard and not lists and not scan", *guard_files()]


def run_guards() -> int:
    return subprocess.run([sys.executable, "-m", *guard_command()], cwd=REPO_ROOT).returncode


def run() -> int:
    """Every step at once (none reads another's result), each one's output in turn; refused where any failed."""
    files = staged_python()
    steps = [("guard suite", guard_command(every=False))]
    if files:
        steps = [("ruff", ["ruff", "check", *files]), ("mypy", ["mypy", *files]),
                 ("Any types", ["idleonwikibot.core.tools.checks.any_types", *files]),
                 ("Pylance types", ["idleonwikibot.core.tools.checks.pyright_types", *files])] + steps
    running = [(label, subprocess.Popen([sys.executable, "-m", *command], cwd=REPO_ROOT, stdout=subprocess.PIPE,
                                        stderr=subprocess.STDOUT, text=True)) for label, command in steps]
    refused = False
    for label, one in running:
        output, _ = one.communicate()
        print(output, end="")
        if one.returncode:
            print(f"pre-commit refused: {label} failed (fix it, or see docs/guide.md)", file=sys.stderr)
            refused = True
    return 1 if refused else 0


def install() -> None:
    _git("config", "core.hooksPath", HOOKS_FOLDER)
