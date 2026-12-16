"""A bar of the Fountain that a Fountain upgrade adds, and what it needs to fill."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusGrant


class FountainBar(Model):
    """A Fountain bar, by the ``t`` the bar rules take: the upgrade that adds it, by its key in the Fountain's
    upgrades (``water:index``), and the bonuses the bar's own branch of `FountainBar_Speed` reads, none where
    nothing raises it."""

    bar: Count
    upgrade: str
    sources: list[StatBonusGrant] = []

    class Meta:
        #: The bonuses that raise the bar's fill, as the page lists them.
        show = ("sources",)

    def render(self) -> str:
        return f"bar {self.bar}: upgrade {self.upgrade}, {len(self.sources)} source(s)"

