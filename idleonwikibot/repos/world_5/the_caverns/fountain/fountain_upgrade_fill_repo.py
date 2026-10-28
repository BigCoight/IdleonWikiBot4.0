"""What each Fountain upgrade's ``$`` is, run from the screen's own expressions."""

from __future__ import annotations

from functools import partial
from typing import Any

from idleonwikibot.core.logic.run_rule import (
    ReadsSave,
    RuleRefused,
    player_state,
    player_states,
    run_rule,
)
from idleonwikibot.facts.world_5.the_caverns.fountain.fountain_fills import FOUNTAIN_FILLS
from idleonwikibot.facts.world_5.the_caverns.fountain.fountain_rules import FOUNTAIN_RULES
from idleonwikibot.models.world_5.the_caverns.fountain.fountain_upgrade_fill import (
    FountainUpgradeFill,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.screen_fill import FORMATTING, Fitted, fitted, number_part
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_repo import (
    FountainUpgradeRepo,
)

#: The ``Holes2`` branches a fill reads that are the player's own state, each with what the screen shows.
STATE = player_states({
    "FountainBar_REQ": "what the fountain's bar needs",
    "Fount_RoyalChance": "the fountain's royal chance",
    "Fount_LuckyCoinChance": "the fountain's lucky coin chance",
    "Fount_DuckMulti": "the fountain's duck multiplier",
    "Fount_DuckChance": "the fountain's duck chance",
})

def upgrade_key(fill: FountainUpgradeFill) -> tuple[int, int]:
    """The upgrade ``fill`` fills, as `FountainUpgradeRepo` keys it: its water (the row's ``group``) and index."""
    return int(fill.water), int(fill.index)


class FountainUpgradeFillRepo(Repository[FountainUpgradeFill]):
    """One row per Fountain upgrade the screen fills ``$`` for, keyed ``water:index``.

    The screen's numbers read ``Holes2("Fountain_BonTOT", water, index)``, an
    upgrade's total bonus; run here as the upgrade's own share, its bonus per
    level times its level, every other upgrade at none. What other systems add
    (``Holes(...)``: the Bolaia studies, the majiks, the bucket upgrades) is
    held at none, as every table leaves out what a save supplies. Each fill is
    fitted (:func:`models.common.level_curve.fit_level_curve`); one that reads
    anything else, or lies on no curve, holds none.
    """
    place = Place("The Caverns", "Fountain", plumbing=True)

    upgrades: FountainUpgradeRepo

    def build(self) -> None:
        fills = self.fact(FOUNTAIN_FILLS)
        rules = self.rules(FOUNTAIN_RULES)
        if fills is None or rules is None:
            return
        per = {(int(one.group), int(one.index)): float(one.bonus_per_level) for one in self.upgrades.as_list}
        for key, expression in fills.dollar.items():
            water, index = (int(one) for one in key.split(":"))
            try:
                one = fitted(self, f"upgrade {key}", partial(_run, number_part(expression), rules, per, (water, index)))
            except ArithmeticError:
                one = Fitted(None, None, ())
            self.add(key, FountainUpgradeFill(water=water, index=index, curve=one.curve, shows=one.shows))


def _run(expression: str, rules: Any, per: dict[tuple[int, int], float], target: tuple[int, int], level: int) -> float:
    """``expression`` with upgrade ``target`` at ``level`` and every other at 0.

    Raises:
        RuleRefused: The expression reads the fountain's state, or returns no number.
    """
    bindings: dict[str, Any] = {
        **FORMATTING,
        "Holes(...)": lambda *_: 0,
        **player_state("the fountain's own save and screen figures", "Holes", "this"),
    }

    def holes2(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name == "Fountain_BonTOT":
            return per.get(target, 0) * level if (int(t), int(i)) == target else 0
        if name in STATE:
            raise STATE[name].refuse(f"Holes2({name!r})")
        if name not in rules:
            raise RuleRefused(f"Holes2({name!r}) reads the fountain's state")
        return rules[name].run(t, i, bindings=bindings)

    bindings["Holes2(...)"] = holes2
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ReadsSave(f"the fill is {value!r}, not a number")
    return float(value)
