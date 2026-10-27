"""``library`` -- write docs/library.md, the catalogue of shared helpers by need."""

from __future__ import annotations

import argparse

from idleonwikibot.core.tools import library


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "library",
        help="Write docs/library.md: every shared function and class by the need it answers.",
    )
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    print(f"{library.LIBRARY_FILE}: {library.write()} lines")
    return 0
