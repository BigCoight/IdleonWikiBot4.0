"""World 2's islands, from the islands screen's own lists and cost rule."""

from __future__ import annotations

import string
from typing import Any

from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_2.island_expeditions.island_expeditions import (
    ISLAND_EXPEDITIONS,
)
from idleonwikibot.models.world_2.island_expeditions.island_expedition import (
    IslandExpedition,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: Letters the cost rule looks for in ``OptionsListAccount[169]``, one per
#: island unlocked. Any distinct letters do: the rule counts them.
LETTERS = list(string.ascii_lowercase)


class IslandExpeditionFacts(Repository[IslandExpedition]):
    """One row per island, keyed by its index.

    The costs are the rule of trigger ``"r"`` run with 0 to 5 islands unlocked;
    it rebuilds the list the screen compares the coins paid with.
    """
    place = Place("Island Expeditions")

    def build(self) -> None:
        found = self.fact(ISLAND_EXPEDITIONS)
        if found is None:
            return
        names, descriptions = found.names, found.descriptions
        rule = found.rules.costs.expression
        try:
            by_unlocked = [self._costs(rule, unlocked) for unlocked in range(len(names))]
        except RuleRefused as error:
            self.refused(f"{ISLAND_EXPEDITIONS.name}", error)
            return
        for index, name in enumerate(names):
            try:
                row = IslandExpedition(
                    index=index,
                    name=name,
                    description=descriptions[index],
                    costs=[costs[index] for costs in by_unlocked],
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"{ISLAND_EXPEDITIONS.name} island {index}: {error}")
                continue
            self.add(str(index), row)

    @staticmethod
    def _costs(rule: str, unlocked: int) -> list[Any]:
        actor: dict[str, Any] = {"_DN2": 0, "_DN3": 0, "_DL1": [], "_GenINFO": {}}
        bindings = {
            "this": actor,
            "OptionsListAccount": {169: "".join(LETTERS[:unlocked])},
            "Number2Letter": LETTERS,
        }
        run_rule(rule, bindings=bindings)
        costs = actor["_GenINFO"].get("6")
        if not isinstance(costs, list):
            raise RuleRefused(f"the cost rule left _GenINFO[6] as {costs!r}")
        return costs
