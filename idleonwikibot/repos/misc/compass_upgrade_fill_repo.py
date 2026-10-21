"""What each Wind Walker compass upgrade's marks are, run from the game's own rule and screen."""

from __future__ import annotations

from functools import partial
from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.misc.compass_fills import COMPASS_FILLS
from idleonwikibot.facts.world7.table_rules import COMPASS_BONUS_RULE
from idleonwikibot.models.common.level_curve import fit_level_curve
from idleonwikibot.models.misc.compass_upgrade_fill import CompassUpgradeFill
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import Place

RULE = "CompassBonus"
SECTION = "CompassUpg"

#: The row of the save that holds each upgrade's level: ``Compass[0][index]``.
LEVEL = 0

#: Number formatting the screen wraps a fill in; it does not change the value.
FORMATTING = ("CommaNotation(...)", "NotateNumber(...)")


class CompassUpgradeFillRepo(Repository[CompassUpgradeFill]):
    """One row per compass upgrade, keyed by its row in ``CompassUpg``.

    The bonus is the game's ``CompassBonus`` run at several levels of the
    upgrade, every other upgrade at 0, and fitted
    (:func:`models.common.level_curve.fit_level_curve`). A ``$`` expression from
    the screen (``facts.misc.compass_fills``) is run the same way; one that
    reads anything else, or writes words, is the player's state.
    """

    sections = (SECTION,)
    place = Place("Compass", plumbing=True)

    def build(self) -> None:
        rules = self.rules(COMPASS_BONUS_RULE)
        if rules is None:
            return
        found = self.fact(COMPASS_FILLS)
        dollars = found.dollar if found is not None else {}
        upgrades = self.section(SECTION)
        for index in range(len(upgrades)):
            bonus = _fit(f'm._customBlock_Windwalker("{RULE}",{index},0)', rules, upgrades, index)
            row = CompassUpgradeFill(index=index, bonus=bonus)
            expression = dollars.get(str(index))
            if expression is not None:
                dollar = _fit(expression.removeprefix('""+'), rules, upgrades, index)
                row = CompassUpgradeFill(index=index, bonus=bonus, dollar=dollar, dollar_reads_save=dollar is None)
            self.add(str(index), row)


def _fit(expression: str, rules: Any, upgrades: Any, index: int) -> Any:
    """The curve ``expression`` lies on as upgrade ``index`` levels, or None."""
    try:
        return fit_level_curve(partial(_run, expression, rules, upgrades, index))
    except RuleRefused:
        return None


def _run(expression: str, rules: Any, upgrades: Any, index: int, level: int) -> float:
    """``expression`` with upgrade ``index`` at ``level`` and every other upgrade at 0.

    Raises:
        RuleRefused: The expression reads the player, or returns no number.
    """
    levels = [0] * len(upgrades)
    levels[index] = level
    bindings: dict[str, Any] = {
        "CustomLists": {"h": {SECTION: upgrades}},
        "Compass": {LEVEL: levels},
        **dict.fromkeys(FORMATTING, lambda value, *_: value),
    }

    def windwalker(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name not in rules:
            raise RuleRefused(f"Windwalker({name!r}) reads the player")
        return rules[name].run(t, i, bindings=bindings)

    bindings["Windwalker(...)"] = windwalker
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise RuleRefused(f"the fill is {value!r}, not a number")
    return float(value)
