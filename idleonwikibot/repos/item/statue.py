"""Statue: each statue with its flair marble."""

from __future__ import annotations

from idleonwikibot.models.item.statue import StatueData
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.item.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.item.statue_repo import StatueRepo


class Statue(Combined[StatueData]):
    """Each statue with its flair marble."""

    primary = StatueRepo
    joins = (Join(StatueFlairRepo, drop=("statue",)),)
