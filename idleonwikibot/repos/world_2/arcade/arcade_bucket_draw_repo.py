"""Each Arcade bucket's rewards, at the chances its code draws them."""

from __future__ import annotations

from decimal import ROUND_HALF_EVEN, Decimal

from idleonwikibot.facts.world_2.arcade.arcade_grants import ARCADE_GRANTS
from idleonwikibot.models.overrides.names.arcade_buckets import ArcadeBucketsFile
from idleonwikibot.models.world_2.arcade.arcade_bucket_draw import ArcadeBucketDraw
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_reward_repo import ArcadeRewardRepo


def panel_rounds_to(code: float, listed: float, said: str) -> bool:
    """Whether the panel's percentage ``said`` is the code's chance written to its own decimals."""
    step = Decimal(1).scaleb(-len(said.partition(".")[2]))
    return Decimal(code * 100).quantize(step, ROUND_HALF_EVEN) == Decimal(listed * 100).quantize(step, ROUND_HALF_EVEN)


def _between(lower: float, upper: float) -> float:
    """A draw's chance: the span between its thresholds, as the short decimals they are written as
    (``.65 - .64`` is ``.01``, where the doubles' difference is not)."""
    return float(Decimal(repr(upper)) - Decimal(repr(lower)))


def panel_agrees(code: float, listed: float | None) -> bool:
    """Whether the bucket panel lists a reward at the code's chance, written to the panel's decimals."""
    return listed is not None and panel_rounds_to(code, listed, f"{listed * 100:g}")


class ArcadeBucketDrawRepo(Repository[ArcadeBucketDraw]):
    """One row per bucket and reward, keyed ``tier:reward``, in the bucket's draw order.

    A bucket's chances are the code's (``arcade_grants``' draws), so a reward
    the panel omits (BallJoePickle) is here and a panel figure the code
    contradicts is kept beside it as ``listed``. A bucket that grants without
    a draw (the jackpot) grants every reward its panel lists, each at 1; a
    panel figure other than 100% there is a problem. A build read before the
    draws were takes the panel's rows as they are.
    """

    place = Place("Arcade")
    rewards: ArcadeRewardRepo

    def build(self) -> None:
        panel: dict[int, list[tuple[str, str, float, str]]] = {}
        for one in self.rewards.as_list:
            panel.setdefault(int(one.tier), []).append(
                (str(one.id), str(one.amount), float(one.chance) / 100, str(one.chance)))
        names = {one.tier: one.name for one in override_file(ArcadeBucketsFile).bucket}
        for tier in sorted(set(panel) ^ set(names)):
            self.version.problem(f"arcade_buckets.toml {'names no' if tier in panel else 'names a missing'} bucket {tier}")
        fact = self.fact(ARCADE_GRANTS)
        draws = fact.buckets if fact is not None and fact.buckets else None
        for tier, listed in sorted(panel.items()):
            drawn = draws.get(str(tier)) if draws is not None else None
            if drawn is not None and not (len(drawn) == 1 and (drawn[0].lower, drawn[0].upper) == (0, 1)):
                said = {reward: (amount, chance) for reward, amount, chance, _ in listed}
                for reward in set(said) - {draw.reward for draw in drawn}:
                    self.version.problem(f"Arcade bucket {tier}'s panel lists {reward}, which its draw never grants")
                for draw in drawn:
                    amount, chance = said.get(draw.reward, (None, None))
                    self.add(f"{tier}:{draw.reward}", ArcadeBucketDraw(
                        tier=tier, bucket=names.get(tier), reward=draw.reward,
                        chance=_between(draw.lower, draw.upper),
                        listed=chance, amount=amount))
                continue
            if drawn is None and draws is not None:
                self.version.problem(f"{ARCADE_GRANTS.name} reads no draw for Arcade bucket {tier}")
            for reward, amount, chance, written in listed:
                if drawn is not None and chance != 1:
                    self.version.problem(f"Arcade bucket {tier} grants without a draw, but its panel gives {reward} {written}%")
                self.add(f"{tier}:{reward}", ArcadeBucketDraw(
                    tier=tier, bucket=names.get(tier), reward=reward, chance=1.0 if drawn is not None else chance, listed=chance, amount=amount))
