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
from idleonwikibot.core.cli.resolve import add_version, bundle_for
from idleonwikibot.core.export.kept_repositories import keeping
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version

#: The folder the pages go in, under a build's export.
PAGES = "evidence"


class _Commands(Protocol):
    """What the command line's subcommands are added to."""

    def add_parser(self, name: str, *, help: str) -> argparse.ArgumentParser: ...


def add_parser(subcommands: _Commands) -> None:
    command = subcommands.add_parser(
        "bonus-evidence",
        help="Write each bonus's words, values and the code that reads them, for judging text against effect.",
    )
    add_version(command)
    add_archive_root(command)
    add_exported_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    from idleonwikibot.core.bonuses.code_keys import keyed_from_code
    from idleonwikibot.core.bonuses.evidence import evidence_book
    from idleonwikibot.core.bonuses.evidence_pages import pages, unjudged, unnamed_page
    from idleonwikibot.core.bonuses.formulas import Formulas
    from idleonwikibot.core.bonuses.game_code import GameCode
    from idleonwikibot.core.bonuses.resolve import bonus_terms
    from idleonwikibot.core.bonuses.unlinked_rows import unlinked_rows
    from idleonwikibot.core.bonuses.unread_rows import unread_rows
    from idleonwikibot.facts.plumbing.bonus_index.screen_formulas import SCREEN_FORMULAS
    from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import STAT_FORMULAS
    from idleonwikibot.repos.plumbing.bonus_index.bonus_entry_repo import BonusEntryRepo
    from idleonwikibot.repos.plumbing.bonus_index.bonus_term_repo import list_readers
    from idleonwikibot.repos.plumbing.bonus_index.exported_rows import exported_rows
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

    exported: Path = args.exported_root
    archive_root: Path = args.archive_root
    wanted: str | None = args.version
    resolved = bundle_for(Archive(archive_root), wanted)
    resolved.report()
    assert resolved.source is not None
    version = keeping(Version(resolved.label))
    loader = Loader.for_version(version)
    stats, entries = loader.get(StatBonusRepo), loader.get(BonusEntryRepo).as_list
    try:
        code = GameCode.load(resolved.label, exported)
    except FileNotFoundError as error:
        return fail(error)
    rows, _, _ = exported_rows(version, {one.repository for one in entries})
    formulas = Formulas.read(stats.fact(STAT_FORMULAS), stats.fact(SCREEN_FORMULAS))
    sources, working = bonus_terms()
    record = stats.fact(STAT_FORMULAS)
    if record is not None:
        sources, _ = keyed_from_code(sources, record, list_readers())
    resolver = stats.resolver({one.repository for one in entries}, sources, working)
    unlinked = unlinked_rows(resolver, {(one.repository, one.key) for one in entries}, code, formulas)
    book = evidence_book(stats.as_list, entries, code, formulas, rows, unlinked)
    unnamed = unread_rows(resolved.source.data, version).unnamed
    folder = exported / resolved.label / PAGES
    folder.mkdir(parents=True, exist_ok=True)
    written = {**pages(book), "_unjudged": unjudged(book), "_unnamed": unnamed_page(unnamed, code)}
    for name, text in written.items():
        (folder / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")
    for standing, (bonuses, readings) in book.counts().items():
        print(f"{standing.value}: {bonuses} bonuses, {readings} readings")
    print(f"rows no stat names: {len(unlinked)}, of which the code reads "
          f"{sum(1 for one in book.readings if not one.stats)}")
    print(f"value shown, no call names it: {sum(1 for one in unnamed if one.shows_a_value)} rows")
    print(f"{len(written)} pages in {folder}")
    return 0
