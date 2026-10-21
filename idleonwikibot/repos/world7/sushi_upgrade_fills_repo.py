"""What each Sushi Station upgrade's ``$`` is, run from the screen's own expressions."""

from __future__ import annotations

from functools import partial
from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.world7.sushi_upgrade_fills import SUSHI_UPGRADE_FILLS
from idleonwikibot.facts.world7.table_rules import SUSHI_RULES
from idleonwikibot.models.common.level_curve import fit_level_curve
from idleonwikibot.models.world7.sushi_upgrade_fills import SushiUpgradeFill
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import Place

SECTION = "SushiUPG"

#: The row of the save that holds each upgrade's level: ``Sushi[2][row]``.
LEVEL = 2

#: The ``SushiStuff`` branches a fill may call whose value reads the station's
#: own progress -- the knowledge every sushi has built, the sparks its
#: fireplaces hold -- and multiplies the upgrade's share. Held at none, as every
#: table leaves out the multipliers a save supplies.
HELD_AT_NONE = frozenset({"KnowledgeBonusTOT", "FireplaceSparkMulti"})


class SushiUpgradeFillsRepo(Repository[SushiUpgradeFill]):
    """One row per upgrade the screen fills ``$`` for, keyed by its row.

    Each expression is the screen's text (``facts.world7.sushi_upgrade_fills``),
    run at several levels of the upgrade with the game's own ``SushiStuff``
    branches (the ``sushi_rules`` fact) and fitted to a curve
    (:func:`models.common.level_curve.fit_level_curve`). An expression that
    reads anything else -- the station's fuel, the sushi found -- is refused
    and its row holds no curve: that ``$`` is not a number a page has.
    """

    sections = (SECTION,)
    place = Place("Sushi Station", plumbing=True)

    def build(self) -> None:
        fills = self.fact(SUSHI_UPGRADE_FILLS)
        rules = self.rules(SUSHI_RULES)
        if fills is None or rules is None:
            return
        upgrades = self.section(SECTION)
        for row, expression in fills.dollar.items():
            number = int(row)
            # The screen writes the number as text (`"" + ...`); the value is the right side.
            plain = expression.removeprefix('""+')
            try:
                found = fit_level_curve(partial(_run, plain, rules, upgrades, number))
            except RuleRefused:
                found = None
            self.add(row, SushiUpgradeFill(row=number, curve=found))


def _run(expression: str, rules: Any, upgrades: Any, row: int, level: int) -> float:
    """``expression`` with upgrade ``row`` at ``level`` and every other upgrade at 0.

    Raises:
        RuleRefused: The expression reads the station's state, or returns no number.
    """
    bindings: dict[str, Any] = {
        "CustomLists": {"h": {SECTION: upgrades}},
        "Sushi": {LEVEL: {row: level}},
    }

    def sushi(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name in HELD_AT_NONE:
            return 0
        if name not in rules:
            raise RuleRefused(f"SushiStuff({name!r}) reads the station's state")
        return rules[name].run(t, i, bindings=bindings)

    bindings["SushiStuff(...)"] = sushi
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise RuleRefused(f"the fill is {value!r}, not a number")
    return float(value)
