"""Each Arcade bucket's rewards, in the order its code draws them, at the chances it draws them, with what each
hands out and the bucket's name."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from decimal import ROUND_HALF_EVEN, Decimal

from idleonwikibot.facts.world_2.arcade.arcade_grants import (
    ARCADE_GRANTS,
    ArcadeGrantsRecord,
    Draw,
)
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Chance, Count, ItemId
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.overrides.names.arcade_buckets import ArcadeBucketsFile
from idleonwikibot.models.world_2.arcade.arcade_bucket_draw import (
    ArcadeBucketDraw,
    ArcadeCodeDraw,
    ArcadeDraw,
)
from idleonwikibot.models.world_2.arcade.arcade_grant import ArcadeGrant
from idleonwikibot.models.world_2.arcade.arcade_reward import picture_number
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.fact_groups import FactGroups
from idleonwikibot.repos._core.grouped import Grouped, GroupedRepo
from idleonwikibot.repos._core.override_joins import JoinOverride
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFacts
from idleonwikibot.repos.world_2.arcade.arcade_reward_repo import ArcadeRewardRepo


def bucket_draws(record: ArcadeGrantsRecord) -> Mapping[str, Sequence[Draw]] | None:
    """Each bucket's draw by its tier, as ``arcade_grants`` reads it; None before the draws were read."""
    return record.buckets


class ArcadeGrantShare(Model):
    """An item a reward hands out, and its share of the reward where it is one of several."""

    item: ItemId
    count: Count
    share: Chance


class ArcadeBucketRewardRepoRow(ArcadeBucketDraw):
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
    rewards: list[ArcadeBucketRewardRepoRow]

    class Meta:
        match_on = "tier"

    def render(self) -> str:
        return f"{self.tier}: {len(self.rewards)} rewards"


class ArcadeBucketRow(ArcadeBucket):
    """A bucket with its name (``overrides/names/arcade_buckets.toml``): the game names none."""

    name: str | None = None


class ArcadeDrawRepo(Repository[ArcadeDraw]):
    """One row per bucket and reward its code draws, keyed ``tier:reward``, in the draw order. The jackpot's one
    draw spans every roll and grants every reward its panel lists, each at 1 (a panel figure other than 100%
    there is a problem); a bucket with no draw (a build read before the draws were) takes the panel's chances."""

    code = FactGroups(ARCADE_GRANTS, bucket_draws, ArcadeCodeDraw, group="tier")
    place = Place("Arcade")
    rewards: ArcadeRewardRepo

    def build(self) -> None:
        drawn = list(self.code.values())
        for draw in drawn:
            if draw.whole:
                self._panel(draw.tier, whole=True)
            else:
                self.add(f"{draw.tier}:{draw.reward}", ArcadeDraw.from_record(draw))
        for tier in sorted({one.tier for one in self.rewards.as_list} - {one.tier for one in drawn}):
            if drawn:
                self.version.problem(f"{ARCADE_GRANTS.name} reads no draw for Arcade bucket {tier}")
            self._panel(tier, whole=False)

    def _panel(self, tier: int, whole: bool) -> None:
        """Bucket ``tier``'s panel rewards: each at 1 where the bucket grants them all, else at the panel's chance."""
        for one in (one for one in self.rewards.as_list if one.tier == tier):
            if whole and one.chance.fraction != 1:
                self.version.problem(f"Arcade bucket {tier} grants without a draw, but its panel gives {one.id} {one.chance}%")
            self.add(f"{tier}:{one.id}", ArcadeDraw(tier=tier, reward=str(one.id), chance=1 if whole else one.chance.fraction))


class ArcadeBucketRewardRepo(Combined[ArcadeBucketRewardRepoRow]):
    """Each drawn reward, keyed ``tier:reward``, with the panel's amount and percent and its grant
    (`ArcadeGrantFacts`) on the reward's id. **A reward the panel lists and the draw never grants is a problem**."""

    primary = ArcadeDrawRepo
    joins = (
        Join(ArcadeRewardRepo, drop=("tier", "id"), rename={"chance": "panel_chance"}),
        Join(ArcadeGrantFacts, on="reward", into="grant"),
    )


class ArcadeBucketRepo(GroupedRepo[ArcadeBucketRow]):
    """The drawn rewards grouped by their bucket, keyed by tier, with its name. **A bucket the names file lacks,
    or a name for a bucket the build lacks, is a problem** (the file's claim)."""

    place = Place("Arcade")
    grouped = Grouped(ArcadeBucketRewardRepo, by="tier", into="rewards")
    overrides = (JoinOverride(ArcadeBucketsFile, "bucket", by="tier", fields=("name",)),)
