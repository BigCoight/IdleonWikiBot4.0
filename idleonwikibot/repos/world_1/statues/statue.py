"""Statue: each statue with its flair marble."""

from __future__ import annotations

from idleonwikibot.models.world_1.statues.statue import StatueData
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_1.statues.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.world_1.statues.statue_repo import StatueRepo


class Statue(Combined[StatueData]):
    """Each statue with its flair marble."""

    primary = StatueRepo
    joins = (Join(StatueFlairRepo, drop=("statue",)),)
