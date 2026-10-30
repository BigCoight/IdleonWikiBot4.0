"""An Arcade bucket's rewards, as the bucket's code draws them, with what each hands out."""

from __future__ import annotations

from decimal import ROUND_HALF_EVEN, Decimal

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Chance, Count, ItemId
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.world_2.arcade.arcade_bucket_draw import ArcadeBucketDraw
from idleonwikibot.models.world_2.arcade.arcade_grant import ArcadeGrant
from idleonwikibot.models.world_2.arcade.arcade_reward import picture_number


class ArcadeGrantShare(Model):
    """An item a reward hands out, and its share of the reward where it is one of several."""

    item: ItemId
    count: Count
    share: Chance


class ArcadeBucketReward(ArcadeBucketDraw):
    """A reward a bucket draws, with what its grant hands out (``grant``: items, account slots,
    currencies, gems, money, a placed picture or a portal; None where the code grants nothing of its
    own). The row works out the rest from these: its picture, whether the panel agrees with the code, and each item's share of the reward."""

    grant: ArcadeGrant | None = None

    @property
    def picture(self) -> int:
        """The number of the reward's picture on the wiki."""
        return picture_number(self.reward)

    @property
    def panel_agrees(self) -> bool:
        """Whether the panel's percent is the code's chance written to the panel's own decimals."""
        if self.panel_chance is None:
            return False
        step = Decimal(1).scaleb(-len(repr(self.panel_chance).partition(".")[2]))
        code = Decimal(Percent.of_fraction(self.chance)).quantize(step, ROUND_HALF_EVEN)
        return code == Decimal(self.panel_chance).quantize(step, ROUND_HALF_EVEN)

    @property
    def items(self) -> list[ArcadeGrantShare]:
        """Each item the grant can hand out, with its share of the reward (``ArcadeGrant.shares``)."""
        if self.grant is None:
            return []
        return [ArcadeGrantShare(item=ItemId(one.item), count=one.qty, share=share)
                for one, share in zip(self.grant.items, self.grant.shares(self.chance), strict=True)]

    def given(self) -> list[tuple[str | None, float]]:
        """What the reward gives when drawn: each item and its share of the reward, or the reward alone at 1;
        nothing for a portal, which drops another ball instead."""
        if self.grant is not None and self.grant.portal:
            return []
        if not self.items:
            return [(None, 1.0)]
        return [(str(one.item), float(one.share)) for one in self.items]

    def derived(self) -> dict[str, object]:
        """The values the row works out from its fields, published beside them."""
        items: dict[str, object] = {"items": self.items} if self.items else {}
        return {"picture": self.picture, "panel_agrees": self.panel_agrees, **items}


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
