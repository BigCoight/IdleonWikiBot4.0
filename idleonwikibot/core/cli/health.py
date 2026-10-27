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
        "known-failures", help="Write tests/KNOWN_FAILURES.md from a JUnit report of one full run.",
    )
    failures.add_argument("junit", type=Path, help="The report from `pytest --junitxml=<file>`.")
    failures.set_defaults(handler=run_known_failures)


def run(args: argparse.Namespace) -> int:
    found = health.rows()
    print(health.render(found))
    return 0 if all(row.holds for row in found) else 1


def run_known_failures(args: argparse.Namespace) -> int:
    print(f"{health.KNOWN_FAILURES}: {known_failures.write(args.junit, health.KNOWN_FAILURES)} failures")
    return 0
