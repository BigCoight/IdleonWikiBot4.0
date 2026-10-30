"""Each Arcade bucket's rewards, at the chances its code draws them."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from decimal import Decimal

from idleonwikibot.facts.world_2.arcade.arcade_grants import (
    ARCADE_GRANTS,
    ArcadeGrantsRecord,
    Draw,
)
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.world_2.arcade.arcade_bucket_draw import (
    ArcadeBucketDraw,
    ArcadeCodeDraw,
    ArcadeDraw,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.fact_groups import FactGroups
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_reward_repo import ArcadeRewardRepo


def _between(lower: float, upper: float) -> float:
    """A draw's chance: the span between its thresholds, as the short decimals they are written as
    (``.65 - .64`` is ``.01``, where the doubles' difference is not)."""
    return float(Decimal(repr(upper)) - Decimal(repr(lower)))


def bucket_draws(record: ArcadeGrantsRecord) -> Mapping[str, Sequence[Draw]] | None:
    """Each bucket's draw by its tier, as ``arcade_grants`` reads it; None before the draws were read."""
    return record.buckets


class ArcadeCodeDrawRepo(Repository[ArcadeCodeDraw]):
    """Each bucket's code draw, keyed ``tier:reward`` (``arcade_grants``); none on a build read before the draws were."""

    draws = FactGroups(ARCADE_GRANTS, bucket_draws, ArcadeCodeDraw, group="tier")
    place = Place("Arcade")
    row_key = "{tier}:{reward}"


class ArcadeDrawRepo(Repository[ArcadeDraw]):
    """One row per bucket and reward its code draws, keyed ``tier:reward``, in the draw order. A bucket that
    grants without a draw (the jackpot: one draw from 0 to 1) grants every reward its panel lists, each at
    1, and a panel figure other than 100% there is a problem; a bucket with no draw (a build read before
    the draws were) takes the panel's chances."""

    place = Place("Arcade")
    code: ArcadeCodeDrawRepo
    rewards: ArcadeRewardRepo

    def build(self) -> None:
        drawn: list[int] = []
        for tier in sorted({one.tier for one in self.code.as_list}):
            draws = [one for one in self.code.as_list if one.tier == tier]
            drawn.append(tier)
            if len(draws) == 1 and (draws[0].lower, draws[0].upper) == (0, 1):
                self._panel(tier, whole=True)
                continue
            for draw in draws:
                self.add(f"{tier}:{draw.reward}", ArcadeDraw(tier=tier, reward=draw.reward, chance=_between(draw.lower, draw.upper)))
        for tier in sorted({one.tier for one in self.rewards.as_list} - set(drawn)):
            if drawn:
                self.version.problem(f"{ARCADE_GRANTS.name} reads no draw for Arcade bucket {tier}")
            self._panel(tier, whole=False)

    def _panel(self, tier: int, whole: bool) -> None:
        """Bucket ``tier``'s panel rewards: each at 1 where the bucket grants them all, else at the panel's chance."""
        for one in (one for one in self.rewards.as_list if one.tier == tier):
            chance = Percent.to_fraction(one.chance)
            if whole and chance != 1:
                self.version.problem(f"Arcade bucket {tier} grants without a draw, but its panel gives {one.id} {one.chance}%")
            self.add(f"{tier}:{one.id}", ArcadeDraw(tier=tier, reward=str(one.id), chance=1 if whole else chance))


class ArcadeBucketDrawRepo(Combined[ArcadeBucketDraw]):
    """Each drawn reward, keyed ``tier:reward``, with the panel's amount and percentage. **A reward the
    panel lists and the draw never grants is a problem** (the join's stray)."""

    primary = ArcadeDrawRepo
    joins = (Join(ArcadeRewardRepo, drop=("tier", "id"), rename={"chance": "panel_chance"}),)
