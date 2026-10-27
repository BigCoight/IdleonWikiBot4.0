"""An Arcade bucket's rewards, in the order its code draws them, with what each hands out."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Chance, Count, ItemId, Numeric


class ArcadeGrantShare(Model):
    """An item a reward hands out, and its share of the reward where it is one of several."""

    item: ItemId
    count: Count
    share: Chance


class ArcadeBucketReward(Model):
    """A reward a bucket draws: its chance by the code, the panel's figure where it differs,
    and what it hands out (items, account slots, currencies, gems, money, a placed picture or a
    portal)."""

    id: str
    #: The number of the reward's picture on the wiki.
    picture: Count
    #: How much one payout gives: a number on most rows, ``50xLV`` where it scales with a level.
    amount: str | None
    chance: Chance
    #: The bucket panel's chance, None where the panel does not list the reward.
    listed: Chance | None
    #: Whether the panel's figure is the code's chance written to the panel's decimals.
    panel_agrees: bool
    items: list[ArcadeGrantShare] = []
    slots: list[Count] = []
    currencies: list[str] = []
    gems: bool = False
    money: bool = False
    placed: str | None = None
    portal: str | None = None


class ArcadeBucket(Model):
    """One bucket's rewards."""

    tier: Count
    name: str | None
    rewards: list[ArcadeBucketReward]

    class Meta:
        match_on = "tier"

    def render(self) -> str:
        return f"{self.tier} {self.name}: {len(self.rewards)} rewards"


class ArcadeOddsItem(Model):
    """One item of a reward that hands out one of several, at its own expected count."""

    item: ItemId
    per_launch: Numeric


class ArcadeOddsTotal(Model):
    """A reward's expected count per ball launched, its portals and jackpot included."""

    id: str
    picture: Count
    per_launch: Numeric
    items: list[ArcadeOddsItem] = []

    class Meta:
        match_on = "id"

    def render(self) -> str:
        return f"{self.id}: {self.per_launch:g} per launch"
