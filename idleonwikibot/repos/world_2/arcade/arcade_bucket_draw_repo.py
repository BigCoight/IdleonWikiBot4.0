"""Each Arcade bucket's rewards, at the chances its code draws them."""

from __future__ import annotations

from decimal import ROUND_HALF_EVEN, Decimal

from idleonwikibot.facts.world_2.arcade.arcade_grants import ARCADE_GRANTS
from idleonwikibot.models.world_2.arcade.arcade_bucket_draw import (
    ArcadeBucketDraw,
    ArcadeDraw,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_reward_repo import ArcadeRewardRepo


def panel_agrees(code: float, panel: float | None) -> bool:
    """Whether the bucket panel's percentage ``panel`` is the code's chance written to the panel's own decimals."""
    if panel is None:
        return False
    step = Decimal(1).scaleb(-len(repr(panel).partition(".")[2]))
    return Decimal(code * 100).quantize(step, ROUND_HALF_EVEN) == Decimal(panel).quantize(step, ROUND_HALF_EVEN)


def _between(lower: float, upper: float) -> float:
    """A draw's chance: the span between its thresholds, as the short decimals they are written as
    (``.65 - .64`` is ``.01``, where the doubles' difference is not)."""
    return float(Decimal(repr(upper)) - Decimal(repr(lower)))


class ArcadeDrawRepo(Repository[ArcadeDraw]):
    """One row per bucket and reward its code draws, keyed ``tier:reward``, in the draw order
    (``arcade_grants``' draws). A bucket that grants without a draw (the jackpot) grants every reward its
    panel lists, each at 1, and a panel figure other than 100% there is a problem; a build read before the
    draws were takes the panel's chances."""

    place = Place("Arcade")
    rewards: ArcadeRewardRepo

    def build(self) -> None:
        fact = self.fact(ARCADE_GRANTS)
        draws = fact.buckets if fact is not None and fact.buckets else {}
        for tier in sorted({one.tier for one in self.rewards.as_list}):
            drawn = draws.get(str(tier))
            if drawn is not None and not (len(drawn) == 1 and (drawn[0].lower, drawn[0].upper) == (0, 1)):
                for draw in drawn:
                    self.add(f"{tier}:{draw.reward}", ArcadeDraw(tier=tier, reward=draw.reward, chance=_between(draw.lower, draw.upper)))
                continue
            if drawn is None and draws:
                self.version.problem(f"{ARCADE_GRANTS.name} reads no draw for Arcade bucket {tier}")
            for one in (one for one in self.rewards.as_list if one.tier == tier):
                if drawn is not None and one.chance != 100:  # noqa: PLR2004 -- a whole grant is the panel's 100%
                    self.version.problem(f"Arcade bucket {tier} grants without a draw, but its panel gives {one.id} {one.chance}%")
                self.add(f"{tier}:{one.id}", ArcadeDraw(tier=tier, reward=str(one.id), chance=1 if drawn is not None else one.chance / 100))


class ArcadeBucketDrawRepo(Combined[ArcadeBucketDraw]):
    """Each drawn reward, keyed ``tier:reward``, with the panel's amount and percentage. **A reward the
    panel lists and the draw never grants is a problem** (the join's stray)."""

    primary = ArcadeDrawRepo
    joins = (Join(ArcadeRewardRepo, drop=("tier", "id"), rename={"chance": "panel_chance"}),)
