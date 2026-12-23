"""``bonus-evidence`` -- write what a reader needs to judge each bonus's text against the game's code.

For every bonus the stat formulas read: its words, its row's values, the stats it reaches and how it
stacks there, and the code around every read, one page a repository under ``evidence/`` in the build's
export. A bonus with no words or no code found is listed in ``_unjudged.md``, and one whose value is shown
but whose number no call names in ``_unnamed.md`` with the loops that may reach it. Prints the counts.
Needs the build's export and its logic.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Protocol

from idleonwikibot.core.cli.common import add_archive_root, add_exported_root, fail
from idleonwikibot.core.cli.resolve import add_version

#: The folder the pages go in, under a build's export.
PAGES = "evidence"


class Commands(Protocol):
    """What the command line's subcommands are added to."""

    def add_parser(self, name: str, *, help: str) -> argparse.ArgumentParser: ...


def add_parser(subcommands: Commands) -> None:
    command = subcommands.add_parser(
        "bonus-evidence",
        help="Write each bonus's words, values and the code that reads them, for judging text against effect.",
    )
    add_version(command)
    add_archive_root(command)
    add_exported_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    from idleonwikibot.core.bonuses.code_checks import text_groups
    from idleonwikibot.core.bonuses.evidence import evidence_book
    from idleonwikibot.core.bonuses.evidence_pages import pages, unjudged, unnamed_page
    from idleonwikibot.core.bonuses.unread_rows import unread_rows
    from idleonwikibot.core.cli.bonus_sources import bonus_sources

    try:
        held = bonus_sources(args)
    except FileNotFoundError as error:
        return fail(error)
    code = held.code.with_events(held.bundle, held.label)
    book = evidence_book(held.stats.as_list, held.entries, code, held.formulas, held.rows, held.unlinked, text_groups())
    unnamed = unread_rows(held.bundle, held.version).unnamed
    exported: Path = args.exported_root
    folder = exported / held.label / PAGES
    folder.mkdir(parents=True, exist_ok=True)
    written = {**pages(book), "_unjudged": unjudged(book), "_unnamed": unnamed_page(unnamed, code)}
    for name, text in written.items():
        (folder / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")
    for standing, (bonuses, readings) in book.counts().items():
        print(f"{standing.value}: {bonuses} bonuses, {readings} readings")
    print(f"rows no stat names: {len(held.unlinked)}, of which the code reads "
          f"{sum(1 for one in book.readings if not one.stats)}")
    print(f"value shown, no call names it: {sum(1 for one in unnamed if one.shows_a_value)} rows")
    print(f"{len(written)} pages in {folder}")
    return 0
