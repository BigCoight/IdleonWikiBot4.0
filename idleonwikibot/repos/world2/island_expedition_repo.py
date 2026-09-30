"""World 2's islands, from the islands screen's own lists and cost rule."""

from __future__ import annotations

import string
from typing import Any

from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.models.world2.island_expedition import IslandExpedition
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import RuleRefused

FACT = "island_expeditions"

#: Letters the cost rule looks for in ``OptionsListAccount[169]``, one per
#: island unlocked. Any distinct letters do: the rule counts them.
LETTERS = list(string.ascii_lowercase)


class IslandExpeditionRepo(Repository[IslandExpedition]):
    """One row per island, keyed by its index.

    The costs are the rule of trigger ``"r"`` run with 0 to 5 islands unlocked;
    it rebuilds the list the screen compares the coins paid with.
    """

    sections = (FACTS,)
    category = "Worlds/2"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        names, descriptions = found["names"], found["descriptions"]
        rule = found["rules"]["costs"]["expression"]
        try:
            by_unlocked = [self._costs(rule, unlocked) for unlocked in range(len(names))]
        except RuleRefused as error:
            self.version.problem(f"{FACT}: {error}")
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
                self.version.problem(f"{FACT} island {index}: {error}")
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
