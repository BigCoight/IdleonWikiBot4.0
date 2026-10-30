"""A reward's expected count per ball launched, totalled over its items."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Amount, Count, ItemId


class ArcadeOddsItem(Model):
    """One item of a reward that hands out one of several, at its own expected count."""

    item: ItemId
    per_launch: Amount


class ArcadeOddsTotal(Model):
    """A reward's expected count per ball launched, its portals and jackpot included."""

    id: str
    picture: Count
    per_launch: Amount
    items: list[ArcadeOddsItem] = []

    class Meta:
        match_on = "id"

    def render(self) -> str:
        return f"{self.id}: {self.per_launch:g} per launch"
