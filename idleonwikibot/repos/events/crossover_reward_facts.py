"""The Idle Skilling Crossover rewards."""

from __future__ import annotations

from idleonwikibot.facts.events.crossover_rewards import CROSSOVER_REWARDS, Drop
from idleonwikibot.models.events.crossover_reward import CrossoverDrop, CrossoverReward
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class CrossoverRewardFacts(Repository[CrossoverReward]):
    """`_customblocks.crossover_rewards`, one row per tier, keyed by tier."""
    place = Place("Events")

    def build(self) -> None:
        found = self.fact(CROSSOVER_REWARDS)
        if found is None:
            return
        for tier in found.tiers:
            try:
                row = CrossoverReward(
                    tier=tier.tier,
                    drops=[_drop(one) for one in tier.drops],
                    raises=dict(tier.raises),
                    sets={name: float(value) for name, value in tier.sets.items()},
                )
            except ValueError as error:
                self.version.problem(f"{CROSSOVER_REWARDS.name} tier {tier.tier}: {error}")
                continue
            self.add(str(row.tier), row)


def _drop(drop: Drop) -> CrossoverDrop:
    """A drop's quantity and count as numbers, or as the code where it computes them."""
    quantity, times = drop.quantity, drop.times
    return CrossoverDrop(
        item=drop.item,
        quantity=None if isinstance(quantity, str) else quantity,
        quantity_computed=quantity if isinstance(quantity, str) else None,
        times=None if isinstance(times, str) else times,
        times_computed=times if isinstance(times, str) else None,
    )
