"""Statue: each statue with its flair marble."""

from __future__ import annotations

from idleonwikibot.models.world_1.statues.statue import StatueData
from idleonwikibot.models.world_1.statues.statue_flair import StatueFlairTier
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_1.statues.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.world_1.statues.statue_repo import StatueRepo


class StatueRow(StatueData):
    """A StatueData row joined with StatueFlairRepo."""

    marble: str | None = None
    unlocked_by: str | None = None
    obtainable: bool | None = None
    tiers: list[StatueFlairTier] | None = None


class Statue(Combined[StatueRow]):
    """Each statue with its flair marble."""

    row = StatueRow

    primary = StatueRepo
    joins = (Join(StatueFlairRepo, drop=("statue",)),)
