"""What each Mr Minehead upgrade's ``$`` is, run from the screen's own expressions."""

from __future__ import annotations

from functools import partial
from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.models.common.level_curve import fit_level_curve
from idleonwikibot.models.world7.minehead_upgrade_fill import MineheadUpgradeFill
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import game_rules
from idleonwikibot.repos.screen_fill import FORMATTING, level_list, number_and_unit

FILLS, RULES = "minehead_upgrade_fills", "minehead_screen_rules"
SECTION = "MineheadUPG"

#: The row of the save that holds each upgrade's level: ``Research[8][row]``.
LEVEL = 8


class MineheadUpgradeFillRepo(Repository[MineheadUpgradeFill]):
    """One row per upgrade the screen fills ``$`` for, keyed by its row.

    A fill that picks a word from a list by the level is read as that list
    (`repos.screen_fill.level_list`). Any other is run at several levels with
    the game's own ``Minehead`` branches (the ``minehead_screen_rules`` fact),
    its formatting taken off, and fitted; one that reads anything else, or lies
    on no curve the notation writes, holds neither.
    """

    sections = (FACTS, SECTION)
    category = "Worlds/7"

    def build(self) -> None:
        fills = code_fact(self, FILLS)
        rules = game_rules(self, RULES)
        if fills is None or rules is None:
            return
        upgrades = self.section(SECTION)
        for row, expression in fills["dollar"].items():
            number = int(row)
            listed = level_list(expression)
            if listed is not None and listed[2] == number:
                self.add(row, MineheadUpgradeFill(row=number, words=listed[0], unit=listed[1]))
                continue
            value, unit = number_and_unit(expression)
            try:
                found = fit_level_curve(partial(_run, value, rules, upgrades, number))
            except (RuleRefused, ArithmeticError):
                # An odds of 0 at level 0 makes "1 in $" infinite: no curve here.
                found = None
            self.add(row, MineheadUpgradeFill(row=number, curve=found, unit=unit if found else ""))


def _run(expression: str, rules: Any, upgrades: Any, row: int, level: int) -> float:
    """``expression`` with upgrade ``row`` at ``level`` and every other upgrade at 0.

    Raises:
        RuleRefused: The expression reads the player, or returns no number.
    """
    levels = [0] * len(upgrades)
    levels[row] = level
    bindings: dict[str, Any] = {
        "CustomLists": {"h": {SECTION: upgrades}},
        "Research": {LEVEL: levels},
        **FORMATTING,
    }

    def minehead(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name not in rules:
            raise RuleRefused(f"Minehead({name!r}) reads the player")
        return rules[name].run(t, i, bindings=bindings)

    bindings["Minehead(...)"] = minehead
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise RuleRefused(f"the fill is {value!r}, not a number")
    return float(value)
