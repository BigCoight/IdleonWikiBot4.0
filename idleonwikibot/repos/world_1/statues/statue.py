"""Statue: each statue with its flair marble."""

from __future__ import annotations

from idleonwikibot.models._core.term_row import WordsInEffect
from idleonwikibot.models.world_1.statues.statue import StatueData
from idleonwikibot.models.world_1.statues.statue_flair import StatueFlairTier
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_1.statues.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.world_1.statues.statue_repo import StatueRepo


class StatueRow(StatueData, WordsInEffect):
    """A statue with its flair marble."""

    marble: str | None = None
    unlocked_by: str | None = None
    obtainable: bool | None = None
    tiers: list[StatueFlairTier] | None = None


class Statue(Combined[StatueRow]):
    """Each statue with its flair marble."""

    primary = StatueRepo
    joins = (Join(StatueFlairRepo, drop=("statue",)),)
