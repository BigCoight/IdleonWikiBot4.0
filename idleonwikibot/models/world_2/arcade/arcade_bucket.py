"""An Arcade bucket's rewards, as the bucket's code draws them, with what each hands out."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Chance, Count, ItemId


class ArcadeGrantShare(Model):
    """An item a reward hands out, and its share of the reward where it is one of several."""

    item: ItemId
    count: Count
    share: Chance


class ArcadeBucketReward(Model):
    """A reward a bucket draws: its chance by the code, the panel's figure where it differs,
    and what it hands out (items, account slots, currencies, gems, money, a placed picture or a
    portal)."""

    #: The bucket that draws it: what the bucket's rows are grouped by.
    tier: Count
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
    rewards: list[ArcadeBucketReward]

    class Meta:
        match_on = "tier"

    def render(self) -> str:
        return f"{self.tier}: {len(self.rewards)} rewards"


class ArcadeBucketRow(ArcadeBucket):
    """A bucket with its name (``overrides/names/arcade_buckets.toml``): the game names none."""

    name: str | None = None
