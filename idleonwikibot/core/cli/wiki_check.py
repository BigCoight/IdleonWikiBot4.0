"""``wiki-check`` -- read-only checks of the live wiki: ``cards`` and ``help``.

``cards`` renders the articles that draw a table through ``Module:GameTable`` and
reports what a script can see wrong in each card. ``help`` compares the local
``Help:Bot Data`` pages with the live templates. Neither writes anything.
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli.common import add_api, api_for, fail
from idleonwikibot.core.wiki import card_check, help_check
from idleonwikibot.core.wiki.client import Wiki, WikiError


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-check",
        help="Read-only checks of the live wiki: the bot's cards, or the Help:Bot Data pages. "
        "Exit status 1 when anything is reported.",
    )
    command.add_argument("what", choices=("cards", "help"), help="Which check to run.")
    command.add_argument("--page", nargs="+", help="cards: check only these pages.")
    command.add_argument("--sample", type=int, default=25,
                         help="cards: pages kept of a module drawn on 100+ articles.")
    command.add_argument("--out", help="cards: write the findings as JSON to this file.")
    add_api(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    wiki = Wiki(api_for(args.api))
    try:
        if args.what == "cards":
            return card_check.run(wiki, args.page, args.sample, args.out)
        return help_check.run(wiki)
    except WikiError as error:
        return fail(error)
