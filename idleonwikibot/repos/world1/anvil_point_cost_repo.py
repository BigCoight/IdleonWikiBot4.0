"""The Anvil's point costs."""

from __future__ import annotations

from idleonwikibot.models.world1.anvil_point_cost import AnvilPointCost
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import GameRule, RuleRefused, game_rules

#: The record the facts pass writes the chain under.
FACT = "anvil_point_costs"
#: The record holding a point's cost and the most points drops buy.
RULES, COST = "anvil_rules", "Costs2"


def _cost(rule: GameRule, bought: int) -> float:
    """The next point's cost with ``bought`` points bought, with no bubble's reduction."""
    return rule.run(bindings={"AnvilPAstats": [0, 0, bought], "DNSM": {"h": {"AlchBubbles": {"h": {"AnvilProdCost": 0}}}}})


class AnvilPointCostRepo(Repository[AnvilPointCost]):
    """`_customblocks.anvil_point_costs`, one row per step, keyed by position.

    The chain is read off the game's code by the extract stage
    (``facts.world1.anvil_points``); a step's range starts where the one before
    it stops. ``anvil_rules`` gives each step's total and the last step's end.
    """

    sections = (FACTS,)
    category = "Worlds/1"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        rules, limits = game_rules(self, RULES), code_fact(self, RULES)
        start = 0
        for index, step in enumerate(found["steps"]):
            end = step["below"] if step["below"] is not None else (limits or {}).get("cap")
            try:
                total = None if rules is None or end is None else round(
                    sum(_cost(rules[COST], bought) for bought in range(int(start), int(end)))
                )
                cost = AnvilPointCost.model_validate(
                    {
                        "index": index,
                        "bought_from": start,
                        "bought_below": step["below"],
                        "item": step["value"],
                        "last_point": end,
                        "total": total,
                    }
                )
            except (RuleRefused, ValueError) as error:
                self.version.problem(f"{FACT} step {index}: {error}")
                continue
            self.add(str(index), cost)
            if cost.bought_below is not None:
                start = cost.bought_below
