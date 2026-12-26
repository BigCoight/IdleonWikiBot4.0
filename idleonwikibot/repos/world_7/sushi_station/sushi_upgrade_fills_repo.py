"""What each Sushi Station upgrade's ``$`` is, run from the screen's own expressions."""

from __future__ import annotations

from functools import partial
from typing import Any

from idleonwikibot.core.logic import new_account
from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.core.logic.run_rule import (
    ReadsSave,
    RuleRefused,
    player_state,
    player_states,
    run_rule,
)
from idleonwikibot.facts.world_7.sushi_station.sushi_rules import SUSHI_RULES
from idleonwikibot.facts.world_7.sushi_station.sushi_upgrade_fills import (
    SUSHI_UPGRADE_FILLS,
)
from idleonwikibot.models.world_7.sushi_station.sushi_upgrade_fills import (
    SushiUpgradeFill,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.screen_fill import fitted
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

SECTION = "SushiUPG"

#: The row of the save that holds each upgrade's level: ``Sushi[2][row]``.
LEVEL = bot_parameter(2, why="an argument or range the bot chooses when it runs the game's rule or samples a table")

#: The row of the save that holds the station's counts, which "You have" readouts show.
COUNTS = bot_parameter(4, why="the save slot the bot binds the station's own count to when it runs the game's rule")

#: The ``SushiStuff`` branches a fill may call whose value reads the station's
#: own progress -- the knowledge every sushi has built, the sparks its
#: fireplaces hold -- and multiplies the upgrade's share. Held at none, as every
#: table leaves out the multipliers a save supplies.
HELD_AT_NONE = frozenset({"KnowledgeBonusTOT", "FireplaceSparkMulti"})


#: The ``SushiStuff`` branches a fill reads that are the player's own state, each with what the screen shows.
STATE = player_states({
    "FuelCap": "the station's fuel cap",
    "FuelGen": "the station's fuel made an hour",
    "UniqueSushi": "how many sushi the station has found",
})

class SushiUpgradeFillsRepo(Repository[SushiUpgradeFill]):
    """One row per upgrade the screen fills ``$`` for, keyed by its row.

    Each expression is the screen's text (``facts.world_7.sushi_station.sushi_upgrade_fills``),
    run at several levels of the upgrade with the game's own ``SushiStuff``
    branches (the ``sushi_rules`` fact) and fitted to a curve
    (:func:`models.common.level_curve.fit_level_curve`). An expression that
    reads anything else -- the station's fuel, the sushi found -- is refused
    and its row holds no curve: that ``$`` is not a number a page has.
    """

    sections = (SECTION,)
    place = Place("Sushi Station", plumbing=True)

    boosts: MenagerieBoostRepo
    doublable: DoublableUpgradesRepo

    def build(self) -> None:
        fills = self.fact(SUSHI_UPGRADE_FILLS)
        rules = self.rules(SUSHI_RULES)
        if fills is None or rules is None:
            return
        upgrades = self.version.section_read_by_rules(SECTION)
        found = {}
        for row, expression in fills.dollar.items():
            # The screen writes the number as text (`"" + ...`); the value is the right side.
            plain = expression.removeprefix('""+')
            found[row] = fitted(self, f"row {row}", partial(_run, plain, rules, upgrades, int(row)))
        doublers = doubler_names(self, self.boosts) if any(one.filled for one in found.values()) else {}
        for row, one in found.items():
            number = int(row)
            self.add(row, SushiUpgradeFill(
                row=number, curve=one.curve, shows=one.shows, doubled_by=doubled_by(one.filled, doublers)
                if one.curve and self.doublable.takes("SushiDoublersOwned", number) else None,
            ))


def _run(expression: str, rules: Any, upgrades: GameValue, row: int, level: int) -> float:
    """``expression`` with upgrade ``row`` at ``level`` and every other upgrade at 0.

    Raises:
        RuleRefused: The expression reads the station's state, or returns no number.
    """
    save = new_account.bindings("Sushi")["Sushi"]
    levels = save[LEVEL] if isinstance(save, list) else None
    if not isinstance(levels, list):
        raise RuleRefused("the new account's Sushi is not a grid of levels")
    levels[row] = level
    bindings: dict[str, Any] = {
        "CustomLists": {"h": {SECTION: upgrades}},
        "Sushi": save,
        **player_state("the station's own count", f"Sushi[{COUNTS}]"),
    }

    def sushi(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name in HELD_AT_NONE:
            return 0
        if name in STATE:
            raise STATE[name].refuse(f"SushiStuff({name!r})")
        if name not in rules:
            raise RuleRefused(f"SushiStuff({name!r}) reads the station's state")
        return rules[name].run(t, i, bindings=bindings)

    bindings["SushiStuff(...)"] = sushi
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ReadsSave(f"the fill is {value!r}, not a number")
    return float(value)
