"""``wiki-check`` -- read-only checks: ``cards``, ``help`` and ``bonus-notes`` of the live wiki, ``folder`` and ``styles`` of ``wiki/``.

``cards`` renders the articles that draw a table through ``Module:GameTable`` and
reports what a script can see wrong in each card. ``help`` compares the local
``Help:Bot Data`` pages with the live templates. ``bonus-notes`` reports a note row that draws
a bonus its list already draws from the game. ``folder`` lists what in ``wiki/`` would stop a
send: an article, a generated ``data.json``, a file with no title. ``styles`` lists a stylesheet's
breakpoint other than 850 px and a colour outside a ``var()``. None writes anything.
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli.common import add_api, api_for, fail
from idleonwikibot.core.wiki import (
    bonus_notes_check,
    card_check,
    handover,
    help_check,
    style_check,
)
from idleonwikibot.core.wiki.client import Wiki, WikiError


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-check",
        help="Read-only checks: the bot's cards, the Help:Bot Data pages, the bonus lists' notes, the wiki/ folder, "
        "or its stylesheets. "
        "Exit status 1 when anything is reported.",
    )
    command.add_argument("what", choices=("cards", "help", "bonus-notes", "folder", "styles"), help="Which check to run.")
    command.add_argument("--page", nargs="+", help="cards: check only these pages.")
    command.add_argument("--sample", type=int, default=25,
                         help="cards: pages kept of a module drawn on 100+ articles.")
    command.add_argument("--out", help="cards: write the findings as JSON to this file.")
    add_api(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if args.what == "folder":
        found = handover.strays()
        for line in found:
            print(f"  {line}")
        print(f"{len(found)} file(s) in wiki/ would stop a send" if found else "wiki/ holds only handed-over pages")
        return 1 if found else 0
    if args.what == "styles":
        found = style_check.problems()
        for line in found:
            print(f"  {line}")
        print(f"{len(found)} style line(s) break the wiki's rules" if found else "every stylesheet keeps the rules")
        return 1 if found else 0
    wiki = Wiki(api_for(args.api))
    try:
        if args.what == "cards":
            return card_check.run(wiki, args.page, args.sample, args.out)
        if args.what == "bonus-notes":
            return bonus_notes_check.run(wiki)
        return help_check.run(wiki)
    except WikiError as error:
        return fail(error)
