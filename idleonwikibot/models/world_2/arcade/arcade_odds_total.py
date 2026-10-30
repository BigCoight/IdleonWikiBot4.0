"""A reward's expected count per ball launched, totalled over its items."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Amount, ItemId
from idleonwikibot.models.world_2.arcade.arcade_odds import ArcadeOdds
from idleonwikibot.models.world_2.arcade.arcade_reward import picture_number


class ArcadeOddsItem(Model):
    """One item of a reward that hands out one of several, at its own expected count."""

    item: ItemId
    per_launch: Amount


class ArcadeOddsTotal(Model):
    """A reward's expected count per ball launched, its portals and jackpot included: its rows of
    `ArcadeOddsRepo` (one per item, for a reward that hands out one of several), totalled."""

    reward: str
    #: The reward's rows, one per item it hands out: what the totals are worked out from, not published.
    odds: list[ArcadeOdds] = Field(exclude=True)

    class Meta:
        match_on = "reward"

    @property
    def per_launch(self) -> float:
        """The reward's expected count per ball launched, over its items, added in their order (``sum`` would
        compensate, and differ in the last digit)."""
        total = 0.0
        for one in self.odds:
            total += float(one.per_launch)
        return total

    @property
    def items(self) -> list[ArcadeOddsItem]:
        """Each item the reward hands out, at its own expected count."""
        return [ArcadeOddsItem(item=ItemId(one.item), per_launch=one.per_launch) for one in self.odds if one.item]

    def derived(self) -> dict[str, object]:
        """The values the row works out from its rows, published beside them."""
        items: dict[str, object] = {"items": self.items} if self.items else {}
        return {"picture": picture_number(self.reward), "per_launch": self.per_launch, **items}

    def render(self) -> str:
        return f"{self.reward}: {self.per_launch:g} per launch"
