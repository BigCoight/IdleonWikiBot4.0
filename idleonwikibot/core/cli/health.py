"""``health`` and ``known-failures``: the ratchets' numbers, and the failing-test list."""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.tools.checks import health, known_failures


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "health", help="Print every number the ratchets hold beside its limit (exit 1 when one is over).",
    )
    command.set_defaults(handler=run)
    failures = subcommands.add_parser(
        "known-failures", help="List the failures of a full run (JUnit report) that tests/KNOWN_FAILURES.md does not name; exit 1 when any.",
    )
    failures.add_argument("junit", type=Path, help="The report from `pytest --junitxml=<file>`.")
    failures.set_defaults(handler=run_known_failures)


def run(args: argparse.Namespace) -> int:
    found = health.rows()
    print(health.render(found))
    return 0 if all(row.holds for row in found) else 1


def run_known_failures(args: argparse.Namespace) -> int:
    new = known_failures.unlisted(args.junit, health.KNOWN_FAILURES)
    for name, message in new:
        print(f"{name}  {message}")
    print(f"{len(new)} failures not named in {health.KNOWN_FAILURES.name}")
    return 1 if new else 0
