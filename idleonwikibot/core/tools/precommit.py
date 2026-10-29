"""The commit gate: ruff and mypy on the staged Python files, then the guard suite.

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

from idleonwikibot.paths import REPO_ROOT

HOOKS_FOLDER = ".githooks"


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


def guard_command() -> list[str]:
    """The pytest arguments that run the guard suite: its marker and its files."""
    return ["pytest", "-q", "-n0", "-m", "guard", *guard_files()]


def run_guards() -> int:
    return subprocess.run([sys.executable, "-m", *guard_command()], cwd=REPO_ROOT).returncode


def _step(label: str, command: list[str]) -> bool:
    done = subprocess.run([sys.executable, "-m", *command], cwd=REPO_ROOT)
    if done.returncode:
        print(f"pre-commit refused: {label} failed (fix it, or see docs/guide.md)", file=sys.stderr)
    return not done.returncode


def run() -> int:
    files = staged_python()
    steps = [("guard suite", guard_command())]
    if files:
        steps = [("ruff", ["ruff", "check", *files]), ("mypy", ["mypy", *files]),
                 ("Any types", ["idleonwikibot.core.tools.checks.any_types", *files]),
                 ("Pylance types", ["idleonwikibot.core.tools.checks.pyright_types", *files])] + steps
    return 0 if all(_step(label, command) for label, command in steps) else 1


def install() -> None:
    _git("config", "core.hooksPath", HOOKS_FOLDER)
