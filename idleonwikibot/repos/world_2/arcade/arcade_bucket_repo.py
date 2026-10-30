"""Each Arcade bucket's rewards, in the order its code draws them, with what each hands out and its name."""

from __future__ import annotations

from idleonwikibot.models.overrides.names.arcade_buckets import ArcadeBucketsFile
from idleonwikibot.models.world_2.arcade.arcade_bucket import (
    ArcadeBucket,
    ArcadeBucketReward,
    ArcadeBucketRow,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.grouped import Grouped, GroupedRepo
from idleonwikibot.repos._core.override_joins import JoinOverride
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_bucket_draw_repo import (
    ArcadeBucketDrawRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFacts


class ArcadeBucketRewardRepo(Combined[ArcadeBucketReward]):
    """Each drawn reward, keyed ``tier:reward``, with its grant (`ArcadeGrantFacts`) joined on the reward's id:
    a reward drawn in several buckets is granted the same way in each."""

    primary = ArcadeBucketDrawRepo
    joins = (Join(ArcadeGrantFacts, on="reward", into="grant"),)


class ArcadeBucketGroupRepo(GroupedRepo[ArcadeBucket]):
    """The drawn rewards grouped by their bucket, keyed by tier."""

    place = Place("Arcade")
    grouped = Grouped(ArcadeBucketRewardRepo, by="tier", into="rewards")


class ArcadeBucketRepo(Combined[ArcadeBucketRow]):
    """Each bucket's rewards with its name. **A bucket the names file lacks, or a name for a bucket the
    build lacks, is a problem** (the file's claim)."""

    primary = ArcadeBucketGroupRepo
    overrides = (JoinOverride(ArcadeBucketsFile, "bucket", by="tier", fields=("name",)),)
