"""``check`` -- a worker's loop after a piece of work: what the change reaches, in seconds.

Runs, on the files changed since ``--base`` (or the files named): ruff and mypy on the Python files,
then one pytest run holding the guard suite and only the tests that import a changed module
(in this process for a few files, a worker per core for many) (:mod:`core.tools.checks.affected`), naming the slowest. Each step says how long it took.
The whole suite is never run; a subject's data page is proven with ``output-compare --subject``.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time

from idleonwikibot.core.tools import precommit
from idleonwikibot.core.tools.checks import affected
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.paths import REPO_ROOT

#: Above this many test files a run uses a worker per core; below it, worker start-up costs more than it saves.
IN_PROCESS = bot_parameter(20, why="where worker start-up stops costing more than it saves")

#: The slowest tests a run names, so a slow one is seen where it is added.
SLOWEST = bot_parameter(5, why="how many of a run's slowest tests it names")


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    check = subcommands.add_parser(
        "check", help="ruff, mypy, the guards and the tests a change reaches, on the changed files.",
    )
    check.add_argument("files", nargs="*", help="The changed files; those changed since --base by default.")
    check.add_argument("--base", default="main", help="What the change is measured from. Default main.")
    check.add_argument("--no-tests", action="store_true", help="ruff, mypy and the guards only.")
    check.set_defaults(handler=run)


def _step(label: str, command: list[str]) -> bool:
    started = time.perf_counter()
    done = subprocess.run([sys.executable, "-m", *command], cwd=REPO_ROOT)
    print(f"-- {label}: {'ok' if not done.returncode else 'FAILED'} in {time.perf_counter() - started:.1f}s")
    return not done.returncode


def run(args: argparse.Namespace) -> int:
    started = time.perf_counter()
    named: list[str] = [str(one) for one in args.files]
    files: list[str] = named or affected.changed_files(str(args.base))
    python = [one for one in files if one.endswith(".py")]
    print(f"{len(files)} changed files, {len(python)} Python")
    passed = True
    if python:
        passed &= _step("ruff", ["ruff", "check", *python])
        passed &= _step("mypy", ["mypy", *python])
        passed &= _step("Any types", ["idleonwikibot.core.tools.checks.any_types", *python])
        passed &= _step("Pylance types", ["idleonwikibot.core.tools.checks.pyright_types", *python])
    guards = precommit.guard_files()
    tests = [] if args.no_tests else [one for one in affected.tests_reaching(files) if one not in guards]
    print(f"tests: the guard suite ({len(guards)} files) and {len(tests)} files the change reaches")
    began = time.perf_counter()
    workers = "auto" if len(tests) > IN_PROCESS else "0"
    # pytest runs in its own process: the CLI never imports it, so a command runs where only the runtime is installed.
    command = [sys.executable, "-m", "pytest", "-q", "-n", workers, "-p", "no:cacheprovider", f"--durations={SLOWEST}", *guards, *tests]
    code = subprocess.run(command, cwd=REPO_ROOT).returncode
    print(f"-- tests: {'ok' if code == 0 else 'FAILED'} in {time.perf_counter() - began:.1f}s")
    print(f"check: {'ok' if passed and code == 0 else 'FAILED'} in {time.perf_counter() - started:.1f}s")
    return 0 if passed and code == 0 else 1
