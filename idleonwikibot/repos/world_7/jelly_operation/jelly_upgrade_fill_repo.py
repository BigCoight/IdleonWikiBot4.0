"""What each Jelly Operator upgrade's ``$`` is, run from the screen's own expressions."""

from __future__ import annotations

from functools import partial
from typing import Any

from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.core.logic.run_rule import (
    ReadsSave,
    RuleRefused,
    player_states,
    run_rule,
)
from idleonwikibot.facts.world_7.jelly_operation.jelly_operation_rules import (
    JELLY_OPERATION_RULES,
)
from idleonwikibot.facts.world_7.jelly_operation.jelly_upgrade_fills import (
    JELLY_UPGRADE_FILLS,
)
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_7.jelly_operation.jelly_upgrade_fill import (
    JellyUpgradeFill,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.screen_fill import FORMATTING, fitted, number_part
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.world_7.luminous_menagerie.doublable_upgrades_repo import (
    DoublableUpgradesRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_boost_repo import (
    MenagerieBoostRepo,
)
from idleonwikibot.repos.world_7.menagerie_doublers import (
    doubled_by,
    doubler_names,
)

SECTION = "JellyUPG"

#: The row of the save that holds each upgrade's level: ``Research[17][row]``.
LEVEL = section_index("Research", "JellyUpgradeFillLevel")


#: The ``JellyOperation`` branches a fill reads that are the player's own state, each with what the screen shows.
STATE = player_states({
    "SlotPurchasesLeft": "the slots the operation has left to buy",
    "EXPMulti": "the operation's EXP multiplier",
    "CurrencyMulti": "the operation's currency multiplier",
    "CellLV_tot": "the operation's cell levels added up",
    "BloodcellDaily": "the blood cells the operation gains a day",
})

class JellyUpgradeFillRepo(Repository[JellyUpgradeFill]):
    """One row per upgrade the screen fills ``$`` for, keyed by its row.

    Each expression is the screen's text (``facts.world_7.jelly_operation.jelly_upgrade_fills``),
    its display formatting taken off (`repos.screen_fill`), run at several
    levels of the upgrade with the game's own ``JellyOperation`` branches (the
    ``jelly_operation_rules`` fact) and fitted. One that reads anything else is
    refused, and its row holds no curve. A row past the list (the screen tests
    for rows 999 and 9999, which no upgrade has) is left out.
    """

    upgrade_rows = Section(Texts, SECTION)
    place = Place("Jelly Operation", plumbing=True)

    boosts: MenagerieBoostRepo
    doublable: DoublableUpgradesRepo

    def build(self) -> None:
        fills = self.fact(JELLY_UPGRADE_FILLS)
        rules = self.rules(JELLY_OPERATION_RULES)
        if fills is None or rules is None:
            return
        upgrades = self.version.section_read_by_rules(SECTION)
        count = len(self.upgrade_rows)
        found = {}
        for row, expression in fills.dollar.items():
            if int(row) < count:
                found[row] = fitted(self, f"row {row}", partial(_run, number_part(expression), rules, upgrades, count, int(row)))
        doublers = doubler_names(self, self.boosts) if any(one.filled for one in found.values()) else {}
        for row, one in found.items():
            number = int(row)
            self.add(row, JellyUpgradeFill(
                row=number, curve=one.curve, shows=one.shows, doubled_by=doubled_by(one.filled, doublers)
                if one.curve and self.doublable.takes("JellyOpDoublersOwned", number) else None,
            ))


def _run(expression: str, rules: Any, upgrades: GameValue, count: int, row: int, level: int) -> float:
    """``expression`` with upgrade ``row`` at ``level`` and every other upgrade at 0.

    Raises:
        RuleRefused: The expression reads the operation's state, or returns no number.
    """
    levels = [0] * count
    levels[row] = level
    bindings: dict[str, Any] = {
        "CustomLists": {"h": {SECTION: upgrades}},
        "Research": {LEVEL: levels},
        **FORMATTING,
    }

    def jelly(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name in STATE:
            raise STATE[name].refuse(f"JellyOperation({name!r})")
        if name not in rules:
            raise RuleRefused(f"JellyOperation({name!r}) reads the operation's state")
        return rules[name].run(t, i, bindings=bindings)

    bindings["JellyOperation(...)"] = jelly
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ReadsSave(f"the fill is {value!r}, not a number")
    return float(value)
