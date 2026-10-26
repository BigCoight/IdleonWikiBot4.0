"""``review-measure`` -- the functions the package holds twice, for the merge review. Read-only."""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.tools.checks import review_measure
from idleonwikibot.paths import PACKAGE_ROOT


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "review-measure",
        help="List every group of functions with one syntax tree (names and docstrings "
        "aside): each is a helper the library should hold once.",
    )
    command.add_argument("--root", type=Path, default=PACKAGE_ROOT, help="The folder to read. Default the package.")
    command.add_argument("--shortest", type=int, default=review_measure.SHORTEST,
                         help="The fewest lines a reported function spans.")
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    groups = review_measure.repeated(args.root, args.shortest)
    for copies in groups:
        print(f"{len(copies)} copies")
        for one in copies:
            print(f"  {one}")
    print(f"{len(groups)} groups, {sum(len(one) for one in groups)} functions")
    return 0
