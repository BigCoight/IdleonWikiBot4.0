"""What the commands that judge a bonus's text read of a build: its bonuses, its stats and its readable code."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from idleonwikibot.core.cli.resolve import bundle_for
from idleonwikibot.core.export.kept_repositories import keeping
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version

if TYPE_CHECKING:
    from collections.abc import Mapping, Sequence

    from idleonwikibot.core.bonuses.formulas import Formulas
    from idleonwikibot.core.bonuses.game_code import GameCode
    from idleonwikibot.core.bonuses.unlinked_rows import Unlinked
    from idleonwikibot.core.extract.game_values import Json
    from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo


@dataclass(frozen=True, slots=True)
class BonusSources:
    """One build's bonuses, and what their evidence and their sweeps are read from."""

    label: str
    version: Version
    bundle: bytes
    stats: StatBonusRepo
    entries: Sequence[BonusEntry]
    code: GameCode
    formulas: Formulas
    #: Each repository's rows as exported, by repository and key.
    rows: Mapping[str, Mapping[str, Mapping[str, Json]]]
    #: The rows no stat names, with the terms the code would read them by.
    unlinked: Sequence[Unlinked]


def bonus_sources(args: argparse.Namespace) -> BonusSources:
    """The build ``args`` names, read for its bonuses.

    Raises:
        FileNotFoundError: If the build's logic was never exported, with the command that writes it.
    """
    from idleonwikibot.core.bonuses.code_keys import keyed_from_code
    from idleonwikibot.core.bonuses.formulas import Formulas
    from idleonwikibot.core.bonuses.game_code import GameCode
    from idleonwikibot.core.bonuses.resolve import bonus_terms
    from idleonwikibot.core.bonuses.unlinked_rows import unlinked_rows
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
    code = GameCode.load(resolved.label, exported)
    version = keeping(Version(resolved.label))
    loader = Loader.for_version(version)
    stats, entries = loader.get(StatBonusRepo), loader.get(BonusEntryRepo).as_list
    rows, _, _ = exported_rows(version, {one.repository for one in entries})
    formulas = Formulas.read(stats.fact(STAT_FORMULAS), stats.fact(SCREEN_FORMULAS))
    sources, working = bonus_terms()
    record = stats.fact(STAT_FORMULAS)
    if record is not None:
        sources, _ = keyed_from_code(sources, record, list_readers())
    resolver = stats.resolver({one.repository for one in entries}, sources, working)
    unlinked = unlinked_rows(resolver, {(one.repository, one.key) for one in entries}, code, formulas)
    return BonusSources(resolved.label, version, resolved.source.data, stats, entries, code, formulas, rows, unlinked)
