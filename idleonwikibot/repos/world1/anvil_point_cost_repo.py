"""The Anvil's point costs."""

from __future__ import annotations

from idleonwikibot.models.world1.anvil_point_cost import AnvilPointCost
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The record the facts pass writes the chain under.
FACT = "anvil_point_costs"


class AnvilPointCostRepo(Repository[AnvilPointCost]):
    """`_customblocks.anvil_point_costs`, one row per step, keyed by position.

    The chain is read off the game's code by the extract stage
    (``core.extract.anvil_points``); a step's range starts where the one before
    it stops.
    """

    sections = (FACTS,)
    category = "Worlds/1"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        start = 0
        for index, step in enumerate(found["steps"]):
            try:
                cost = AnvilPointCost.model_validate(
                    {
                        "index": index,
                        "bought_from": start,
                        "bought_below": step["below"],
                        "item": step["value"],
                    }
                )
            except ValueError as error:
                self.version.problem(f"{FACT} step {index}: {error}")
                continue
            self.add(str(index), cost)
            if cost.bought_below is not None:
                start = cost.bought_below
