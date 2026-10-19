"""``wiki-help-index`` -- the index of notes pages at the foot of ``Help:Bot Data/Notes``.

Reads the live wiki and prints the rows. ``--write`` rewrites the rows in the
local ``wiki/Help_Bot_Data_Notes.wiki``; no wiki page is written.
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli.common import add_api, api_for, fail
from idleonwikibot.core.wiki import help_index
from idleonwikibot.core.wiki.client import Wiki, WikiError


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-help-index",
        help="Print the notes-pages index of Help:Bot Data/Notes, built from the live wiki; "
        "with --write rewrite it in the local file.",
    )
    command.add_argument("--write", action="store_true", help="Rewrite the rows in the local notes page.")
    add_api(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        text, count = help_index.build(Wiki(api_for(args.api)))
    except WikiError as error:
        return fail(error)
    if not args.write:
        print(text)
        return 0
    help_index.write(text)
    print(f"{count} rows written to {help_index.FILE.name}")
    return 0
