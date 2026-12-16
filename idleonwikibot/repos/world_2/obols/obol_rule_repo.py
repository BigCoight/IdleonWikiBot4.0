"""Obol combining and fragmenting, run from the game's own rules."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.arithmetic import real, whole
from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_2.obols.obol_rules import OBOL_RULES
from idleonwikibot.models.world_2.obols.obol_rule import ObolRule
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo

#: The obols' ``typeGen`` share this prefix.
OBOL = "aObol"

#: The achievement that raises the fragments.
ACHIEVEMENT = bot_parameter(99, why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class ObolRuleRepo(Repository[ObolRule]):
    """One row per obol item, keyed by its item id.

    A combine's draws are ``1 == randomInt(low, high)``: the chance is one over
    the draw's span where 1 is in it, and 0 where ``low`` is past it.
    """
    place = Place("Obols", plumbing=True)

    details: ItemDetailRepo

    def build(self) -> None:
        found = self.fact(OBOL_RULES)
        if found is None:
            return
        rules = {key: rule.expression for key, rule in found.rules.items()}
        for detail in self.details.as_list:
            if not str(detail.type_gen).startswith(OBOL):
                continue
            try:
                row = self._row(rules, detail.internal_name, detail.item_id, detail.sell_price)
            except (RuleRefused, ValueError) as error:
                self.refused(f"{OBOL_RULES.name} {detail.internal_name}", error)
                return
            self.add(row.item, row)

    def _row(self, rules: dict[str, str], item: str, tier: int, price: int) -> ObolRule:
        definitions = {"h": {item: {"h": {"ID": tier, "sellPrice": price}}}}
        base: dict[str, Any] = {
            "ItemDefinitionsGET": definitions,
            "this": {"_DummyText": item, "_ScrollCircleINFO": {"35": item}},
        }

        def earned(done: bool) -> dict[str, Any]:
            register = {ACHIEVEMENT: -1 if done else 0}
            return {
                **base,
                "AchieveStatus(...)": lambda one: run_rule(rules["achievement"], ("e",), (one,), {"AchieveReg": register}),
            }

        def run(key: str, **extra: Any) -> float:
            return real(run_rule(rules[key], ("t",), (item,), {**base, **extra}))

        return ObolRule(
            item=item,
            tier=tier,
            combine_chance=_chance(run("success_low"), run("success_high")),
            loss_chance=_chance(run("loss_low"), run("loss_high")),
            fragment_cost=int(run("fragment_cost")),
            coin_cost=run("coin_cost"),
            fragments=whole(run_rule(rules["fragments"], bindings=earned(False))),
            fragments_with_achievement=whole(run_rule(rules["fragments"], bindings=earned(True))),
        )


def _chance(low: float, high: float) -> float:
    """The chance ``randomInt(low, high)`` draws 1."""
    return 1 / (high - low + 1) if low <= 1 <= high else 0.0
