"""What each Jelly Operator upgrade's ``$`` is, run from the screen's own expressions."""

from __future__ import annotations

from functools import partial
from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.world7.jelly_upgrade_fills import JELLY_UPGRADE_FILLS
from idleonwikibot.facts.world7.table_rules import JELLY_OPERATION_RULES
from idleonwikibot.models.common.level_curve import fit_level_curve
from idleonwikibot.models.world7.jelly_upgrade_fill import JellyUpgradeFill
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import section_index
from idleonwikibot.repos.places import Place
from idleonwikibot.repos.screen_fill import FORMATTING, number_part

SECTION = "JellyUPG"

#: The row of the save that holds each upgrade's level: ``Research[17][row]``.
LEVEL = section_index("Research", "JellyUpgradeFillLevel")


class JellyUpgradeFillRepo(Repository[JellyUpgradeFill]):
    """One row per upgrade the screen fills ``$`` for, keyed by its row.

    Each expression is the screen's text (``facts.world7.jelly_upgrade_fills``),
    its display formatting taken off (`repos.screen_fill`), run at several
    levels of the upgrade with the game's own ``JellyOperation`` branches (the
    ``jelly_operation_rules`` fact) and fitted. One that reads anything else is
    refused, and its row holds no curve. A row past the list (the screen tests
    for rows 999 and 9999, which no upgrade has) is left out.
    """

    sections = (SECTION,)
    place = Place("Jelly Operation", plumbing=True)

    def build(self) -> None:
        fills = self.fact(JELLY_UPGRADE_FILLS)
        rules = self.rules(JELLY_OPERATION_RULES)
        if fills is None or rules is None:
            return
        upgrades = self.section(SECTION)
        for row, expression in fills.dollar.items():
            number = int(row)
            if number >= len(upgrades):
                continue
            try:
                found = fit_level_curve(
                    partial(_run, number_part(expression), rules, upgrades, number)
                )
            except RuleRefused:
                found = None
            self.add(row, JellyUpgradeFill(row=number, curve=found))


def _run(expression: str, rules: Any, upgrades: Any, row: int, level: int) -> float:
    """``expression`` with upgrade ``row`` at ``level`` and every other upgrade at 0.

    Raises:
        RuleRefused: The expression reads the operation's state, or returns no number.
    """
    levels = [0] * len(upgrades)
    levels[row] = level
    bindings: dict[str, Any] = {
        "CustomLists": {"h": {SECTION: upgrades}},
        "Research": {LEVEL: levels},
        **FORMATTING,
    }

    def jelly(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name not in rules:
            raise RuleRefused(f"JellyOperation({name!r}) reads the operation's state")
        return rules[name].run(t, i, bindings=bindings)

    bindings["JellyOperation(...)"] = jelly
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise RuleRefused(f"the fill is {value!r}, not a number")
    return float(value)
