"""ArcadeReward: each reward of each bucket, in the bucket's draw order, with the reward table's listing."""

from __future__ import annotations

from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_2.arcade.arcade_bucket_draw import ArcadeBucketDraw
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_2.arcade.arcade_bucket_draw_repo import (
    ArcadeBucketDrawRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_reward_repo import ArcadeRewardRepo


class ArcadeRewardRow(ArcadeBucketDraw):
    """A reward of a bucket, in the bucket's draw order, with the reward table's listing."""

    reward_chance: Numeric | None = None


class ArcadeReward(Combined[ArcadeRewardRow]):
    """Each reward of each bucket, in the bucket's draw order, with the reward table's listing."""

    primary = ArcadeBucketDrawRepo
    joins = (Join(ArcadeRewardRepo, drop=("tier", "id", "amount"), rename={"chance": "reward_chance"}),)
