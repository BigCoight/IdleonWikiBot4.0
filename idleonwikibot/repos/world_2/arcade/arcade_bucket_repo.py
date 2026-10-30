"""Each Arcade bucket's rewards, in the order its code draws them, with what each hands out and its name."""

from __future__ import annotations

from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.overrides.names.arcade_buckets import ArcadeBucketsFile
from idleonwikibot.models.world_2.arcade.arcade_bucket import (
    ArcadeBucket,
    ArcadeBucketReward,
    ArcadeBucketRow,
    ArcadeGrantShare,
)
from idleonwikibot.models.world_2.arcade.arcade_bucket_draw import ArcadeBucketDraw
from idleonwikibot.models.world_2.arcade.arcade_reward import picture_number
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.grouped import Grouped, GroupedRepo
from idleonwikibot.repos._core.override_joins import JoinOverride
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_bucket_draw_repo import (
    ArcadeBucketDrawRepo,
    panel_agrees,
)
from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFacts


class ArcadeBucketRewardRepo(Repository[ArcadeBucketReward]):
    """Each drawn reward, keyed ``tier:reward``, with what it hands out (`ArcadeGrantFacts`): its items,
    each with its share where the code picks one of several, and the other kinds of grant."""

    place = Place("Arcade")

    draws: ArcadeBucketDrawRepo
    grants: ArcadeGrantFacts

    def build(self) -> None:
        for key, one in self.draws.items():
            self.add(key, self._reward(one))

    def _reward(self, one: ArcadeBucketDraw) -> ArcadeBucketReward:
        listed = None if one.panel_chance is None else one.panel_chance / 100
        agrees = panel_agrees(one.chance, one.panel_chance)
        grant = self.grants.get(one.reward)
        if grant is None:
            return ArcadeBucketReward(tier=one.tier, id=one.reward, picture=picture_number(one.reward), amount=one.amount,
                                      chance=one.chance, listed=listed, panel_agrees=agrees)
        shares = [ArcadeGrantShare(item=ItemId(item.item), count=item.qty, share=share)
                  for item, share in zip(grant.items, grant.shares(one.chance), strict=True)]
        return ArcadeBucketReward(
            tier=one.tier, id=one.reward, picture=picture_number(one.reward), amount=one.amount, chance=one.chance,
            listed=listed, panel_agrees=agrees, items=shares, slots=grant.slots, currencies=grant.currencies,
            gems=grant.gems, money=grant.money, placed=grant.placed, portal=grant.portal,
        )


class ArcadeBucketGroupRepo(GroupedRepo[ArcadeBucket]):
    """The drawn rewards grouped by their bucket, keyed by tier."""

    place = Place("Arcade")
    grouped = Grouped(ArcadeBucketRewardRepo, by="tier", into="rewards")


class ArcadeBucketRepo(Combined[ArcadeBucketRow]):
    """Each bucket's rewards with its name. **A bucket the names file lacks, or a name for a bucket the
    build lacks, is a problem** (the file's claim)."""

    primary = ArcadeBucketGroupRepo
    overrides = (JoinOverride(ArcadeBucketsFile, "bucket", by="tier", fields=("name",)),)
