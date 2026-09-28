"""The Idle Skilling Crossover rewards."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.crossover_reward import CrossoverReward
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The record the facts pass writes the rewards under.
FACT = "crossover_rewards"


class CrossoverRewardRepo(Repository[CrossoverReward]):
    """`_customblocks.crossover_rewards`, one row per tier, keyed by tier."""

    sections = (FACTS,)
    category = "Events"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for tier in found["tiers"]:
            try:
                row = CrossoverReward.model_validate({**tier, "drops": [_drop(one) for one in tier["drops"]]})
            except ValueError as error:
                self.version.problem(f"{FACT} tier {tier.get('tier')}: {error}")
                continue
            self.add(str(row.tier), row)


def _drop(drop: dict[str, Any]) -> dict[str, Any]:
    """A drop's quantity and count as numbers, or as the code where it computes them."""
    quantity, times = drop["quantity"], drop["times"]
    return {
        "item": drop["item"],
        "quantity": None if isinstance(quantity, str) else quantity,
        "quantity_computed": quantity if isinstance(quantity, str) else None,
        "times": None if isinstance(times, str) else times,
        "times_computed": times if isinstance(times, str) else None,
    }
