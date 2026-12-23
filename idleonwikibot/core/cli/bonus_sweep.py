"""``bonus-sweep`` -- run bonuses at each of their levels, beside the figure their text gives.

Each bonus's level is set on a trial account, and its value and the stats that read it are run: a
table a bonus, flagged where the effect stops growing, moves only at some levels, or is not the
text's figure (:mod:`core.bonuses.level_sweep`). Name the bonuses with ``--only "<Repository>|<key>"``,
or a whole repository with ``--repository``; ``--every`` runs all of them and takes hours. Tables are
printed, and a sweep of more than a few is written to ``sweep/`` in the build's export too.
Needs the build's export and its logic.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path
from typing import TYPE_CHECKING

from idleonwikibot.core.cli.bonus_evidence import Commands
from idleonwikibot.core.cli.common import add_archive_root, add_exported_root, fail
from idleonwikibot.core.cli.resolve import add_version
from idleonwikibot.core.text import distinct

if TYPE_CHECKING:
    from idleonwikibot.core.bonuses.terms import Term
    from idleonwikibot.core.cli.bonus_sources import BonusSources
    from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry

#: The folder the tables go in, under a build's export.
TABLES = "sweep"


def add_parser(subcommands: Commands) -> None:
    command = subcommands.add_parser(
        "bonus-sweep",
        help="Run bonuses at each of their levels, and flag caps, steps and figures other than the text's.",
    )
    add_version(command)
    add_archive_root(command)
    add_exported_root(command)
    which = command.add_mutually_exclusive_group(required=True)
    which.add_argument("--only", nargs="+", metavar="REPOSITORY|KEY", help="The bonuses to run.")
    which.add_argument("--repository", help="Run every bonus of one repository.")
    which.add_argument("--every", action="store_true", help="Run every bonus of the build: hours.")
    command.set_defaults(handler=run)


def swept(held: BonusSources) -> Iterator[tuple[BonusEntry, list[Term], list[str]]]:
    """Each bonus with the terms it is read by and the stats that read it, those no stat names after the rest."""
    from idleonwikibot.core.bonuses.game_code import WHOLE, written_term
    from idleonwikibot.models._core.bonus_face import BonusFace
    from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
    from idleonwikibot.models.plumbing.bonus_index.stat_bonus import BonusKey

    used: dict[BonusKey, list[tuple[str, str]]] = defaultdict(list)
    for stat in held.stats.as_list:
        for grant in stat.grants:
            if not grant.via:
                used[grant.bonus].append((stat.id, grant.term))
    for entry in held.entries:
        reads = used[entry.bonus]
        yield entry, [written_term(one) for one in sorted({term for _, term in reads})], distinct(stat for stat, _ in reads)
    for row in held.unlinked:
        places = [read.place.removesuffix(WHOLE) for term in row.terms for read in held.code.reads(term) if not read.handler]
        entry = BonusEntry.given(BonusKey(row.repository, row.key, None, row.text), BonusFace(text=row.text))
        yield entry, [*row.terms], distinct(one for one in places if one in held.formulas.rules)


def run(args: argparse.Namespace) -> int:
    from idleonwikibot.core.bonuses.level_sweep import Sweeper, table
    from idleonwikibot.core.cli.bonus_sources import bonus_sources
    from idleonwikibot.repos._core.rule_runs import environment

    named: list[str] | None = args.only
    only = named if named is not None else []
    every: bool = args.every
    repository: str | None = args.repository
    try:
        held = bonus_sources(args)
    except FileNotFoundError as error:
        return fail(error)
    sweeper = Sweeper(held.formulas, environment(held.stats).with_calls(held.formulas.calls()))
    asked = [one for one in swept(held) if f"{one[0].repository}|{one[0].key}" in only or every or one[0].repository == repository]
    missing = sorted(set(only) - {f"{entry.repository}|{entry.key}" for entry, _, _ in asked})
    if missing or not asked:
        return fail(f"no such bonus: {', '.join(missing) or repository}")
    exported: Path = args.exported_root
    folder = exported / held.label / TABLES
    by_repository: dict[str, list[str]] = defaultdict(list)
    flagged = 0
    for entry, terms, stats in asked:
        found = sweeper.sweep(entry, terms, stats, held.rows.get(entry.repository, {}).get(entry.key, {}))
        flagged += bool(found.flags)
        by_repository[entry.repository].append(table(found))
        if only:
            print(table(found) + "\n")
    if not only:
        folder.mkdir(parents=True, exist_ok=True)
        for name, tables in by_repository.items():
            (folder / f"{name}.txt").write_text("\n\n".join(tables) + "\n", encoding="utf-8", newline="\n")
        print(f"tables in {folder}")
    print(f"{len(asked)} bonuses run, {flagged} flagged")
    return 0
