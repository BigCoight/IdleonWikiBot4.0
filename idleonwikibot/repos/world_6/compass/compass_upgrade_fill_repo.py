"""What each Wind Walker compass upgrade's marks are, run from the game's own rule and screen."""

from __future__ import annotations

from functools import partial
from typing import Any

from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.core.logic.run_rule import (
    ReadsSave,
    RuleRefused,
    player_state,
    player_states,
    run_rule,
)
from idleonwikibot.facts.world_6.compass.compass_bonus_rule import COMPASS_BONUS_RULE
from idleonwikibot.facts.world_6.compass.compass_fills import COMPASS_FILLS
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.compass.compass_upgrade_fill import CompassUpgradeFill
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.screen_fill import fitted

RULE = "CompassBonus"
SECTION = "CompassUpg"

#: The row of the save that holds each upgrade's level: ``Compass[0][index]``.
LEVEL = bot_parameter(0, why="an argument or range the bot chooses when it runs the game's rule or samples a table")

#: Number formatting the screen wraps a fill in; it does not change the value.
FORMATTING = ("CommaNotation(...)", "NotateNumber(...)")


#: The ``Windwalker`` branches a fill reads that are the player's own state, each with what the screen shows.
STATE = player_states({
    "TempestWepDropChance": "the player's chance to find a Tempest weapon",
    "TempestStoneDropChance": "the player's chance to find a Tempest stone",
    "TempestMedallionDropChance": "the player's chance to find a Tempest medallion",
    "TempestRingDropChance": "the player's chance to find a Tempest ring",
})

class CompassUpgradeFillRepo(Repository[CompassUpgradeFill]):
    """One row per compass upgrade, keyed by its row in ``CompassUpg``.

    The bonus is the game's ``CompassBonus`` run at several levels of the
    upgrade, every other upgrade at 0, and fitted
    (:func:`models.common.level_curve.fit_level_curve`). A ``$`` expression from
    the screen (``facts.world_6.compass.compass_fills``) is run the same way; one that
    reads anything else, or writes words, is the player's state.
    """

    upgrade_rows = Section(Texts, SECTION)
    place = Place("Compass", plumbing=True)

    def build(self) -> None:
        rules = self.rules(COMPASS_BONUS_RULE)
        if rules is None:
            return
        found = self.fact(COMPASS_FILLS)
        dollars = found.dollar if found is not None else {}
        upgrades = self.version.section_read_by_rules(SECTION)
        count = len(self.upgrade_rows)
        for index in range(count):
            bonus = self._fit(f'm._customBlock_Windwalker("{RULE}",{index},0)', rules, upgrades, count, index)
            row = CompassUpgradeFill(index=index, bonus=bonus)
            expression = dollars.get(str(index))
            if expression is not None:
                dollar = fitted(self, f"upgrade {index}", partial(_run, expression.removeprefix('""+'), rules, upgrades, count, index))
                row = CompassUpgradeFill(
                    index=index, bonus=bonus, dollar=dollar.curve, dollar_reads_save=dollar.curve is None,
                    shows=dollar.shows,
                )
            self.add(str(index), row)

    def _fit(self, expression: str, rules: Any, upgrades: GameValue, count: int, index: int) -> Any:
        """The curve ``expression`` lies on as upgrade ``index`` levels, or None; a broken read is reported."""
        return fitted(self, f"upgrade {index}", partial(_run, expression, rules, upgrades, count, index)).curve


def _run(expression: str, rules: Any, upgrades: GameValue, count: int, index: int, level: int) -> float:
    """``expression`` with upgrade ``index`` at ``level`` and every other upgrade at 0.

    Raises:
        RuleRefused: The expression reads the player, or returns no number.
    """
    levels = [0] * count
    levels[index] = level
    bindings: dict[str, Any] = {
        "CustomLists": {"h": {SECTION: upgrades}},
        "Compass": {LEVEL: levels},
        **dict.fromkeys(FORMATTING, lambda value, *_: value),
        **player_state("the player's own stats and counters", "TotalStats(...)", "DNSM", "OptionsListAccount"),
    }

    def windwalker(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name in STATE:
            raise STATE[name].refuse(f"Windwalker({name!r})")
        if name not in rules:
            raise RuleRefused(f"Windwalker({name!r}) reads the player")
        return rules[name].run(t, i, bindings=bindings)

    bindings["Windwalker(...)"] = windwalker
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ReadsSave(f"the fill is {value!r}, not a number")
    return float(value)
