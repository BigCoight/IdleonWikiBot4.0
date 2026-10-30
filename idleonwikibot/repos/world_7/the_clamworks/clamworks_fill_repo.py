"""What each Clamworks upgrade's ``$`` is, run from the screens' own expressions."""

from __future__ import annotations

import re
from collections.abc import Callable
from functools import partial
from typing import Any

from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.core.logic.run_rule import (
    ReadsSave,
    RuleRefused,
    player_state,
    run_rule,
)
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_rules import MENAGERIE_RULES
from idleonwikibot.facts.world_7.the_clamworks.clam_value_rules import CLAM_VALUE_RULES
from idleonwikibot.facts.world_7.the_clamworks.clamworks_fills import CLAMWORKS_FILLS
from idleonwikibot.models._core.common.level_curve import (
    TOLERANCE,
    LevelCurve,
    fit_level_curve,
    levels_for,
)
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_7.the_clamworks.clamworks_fill import ClamworksFill
from idleonwikibot.overrides.constants import bot_parameter, section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos._core.screen_fill import FORMATTING, number_part

SECTION = "Spelunky"

#: ``Spelunky[28]`` holds each upgrade's bonus per level, the Scurgeworks' following the Pearl page's.
PER_LEVEL = section_index("Spelunky", "ClamBonuses")
#: The Pearl page's upgrades come first in ``Spelunky``'s lists; the Scurgeworks' follow them.
PAGE_LENGTH = section_column(9)
#: Where each page keeps an upgrade's level: ``OptionsListAccount[455 + place]``, ``Menagerie[5][place]``.
FIRST_LEVEL = section_column(455)
#: The levels a fill is fitted to: the game sets no most level, and a power fill leaves the range of a
#: number (``100^level``) past 154.
FIT_TO = bot_parameter(100, why="a bound, step or probe of the bot's own search, not a value of the game")
#: The save lists as far as a rule reads them.
SAVE_LENGTH = bot_parameter(700, why="an argument or range the bot chooses when it runs the game's rule or samples a table")

#: A fill that is one number from ``Thingies`` rounded down: its rule is written out when no curve fits.
ROUNDED = re.compile(
    r'^Math\.floor\(\w+\._customBlock_Thingies\("(?P<key>\w+)",(?P<t>\d+),(?P<i>\d+)\)\)$'
)


class ClamworksFillRepo(Repository[ClamworksFill]):
    """One row per upgrade the screens fill ``$`` for, keyed ``"<place>:<page>"``.

    Each expression is the screen's text (``facts.world_7.the_clamworks.clamworks_fills``), its display
    formatting taken off (`repos.screen_fill`), run at several levels of the upgrade with the
    game's own ``Thingies`` and ``MenagerieStuff`` rules and fitted. Every other upgrade is
    at level 0 and the player's Multikill at none, so the number is the upgrade's own. A fill
    that reads anything else is refused and its row holds no curve; one that is a count
    stopping at a most holds the rule as a formula.
    """

    spelunky_rows = Section(Texts, SECTION)
    place = Place("The Clamworks", plumbing=True)

    def build(self) -> None:
        fills, things, menagerie = (
            self.fact(CLAMWORKS_FILLS),
            self.rules(CLAM_VALUE_RULES),
            self.rules(MENAGERIE_RULES) or {},
        )
        if fills is None or things is None:
            return
        lists = self.version.section_read_by_rules(SECTION)
        rows = self.spelunky_rows
        if PER_LEVEL not in rows:
            return
        for key, expression in fills.dollar.items():
            place, page = (int(one) for one in key.split(":"))
            if place + PAGE_LENGTH * page >= len(rows[PER_LEVEL].values):
                continue
            number = number_part(expression)
            refusal: RuleRefused | None = None
            try:
                value_at = partial(_run, number, things, menagerie, lists, place, page)
                found = _roundest(fit_level_curve(value_at, FIT_TO), value_at)
            except RuleRefused as error:
                found, refusal = None, error
            formula = None
            if found is None:
                try:
                    formula = _formula(number, things, place)
                except RuleRefused:
                    # Probe: a fill with no curve may still be one rule's formula; the curve's refusal is reported.
                    formula = None
            if found is None and formula is None and refusal is not None:
                self.refused(f"fill {key}", refusal)
            shows = refusal.shows if found is None and formula is None and isinstance(refusal, ReadsSave) else None
            self.add(key, ClamworksFill(key=key, place=place, page=page, curve=found, formula=formula, shows=shows))


def _roundest(
    found: LevelCurve | None, value_at: Callable[[int], float]
) -> LevelCurve | None:
    """``found`` with its constants rounded as far as it still lies on the fill's values.

    The screen rounds the fill to a hundredth, which moves a fitted discount or decay by a few
    thousandths (``24.97`` for ``25``); the roundest constants that fit every level are the game's.
    """
    if found is None or found.kind not in {"cheaper", "decay"}:
        return found
    values = {level: value_at(level) for level in levels_for(FIT_TO)}
    for digits in range(4):
        rounded = found.model_copy(
            update={
                "per": round(found.per, digits),
                "x1": round(found.x1, digits),
                "x2": round(found.x2, digits),
            }
        )
        if all(
            abs(rounded.at(level) - value) <= TOLERANCE for level, value in values.items()
        ):
            return rounded
    return found


def _bindings(lists: GameValue, place: int, page: int, level: int) -> dict[str, Any]:
    """The save with the upgrade at ``level`` and every other upgrade at 0."""
    account, owned = [0.0] * SAVE_LENGTH, [0.0] * SAVE_LENGTH
    (owned if page else account)[(0 if page else FIRST_LEVEL) + place] = float(level)
    return {
        "CustomLists": {"h": {SECTION: lists}},
        "OptionsListAccount": account,
        "Menagerie": [[0.0] * 20, [], [], [], [], owned],
        **FORMATTING,
        **player_state("the players on the map", "OtherPlayers"),
    }


def _run(
    expression: str,
    things: Any,
    menagerie: Any,
    lists: GameValue,
    place: int,
    page: int,
    level: int,
) -> float:
    """``expression`` with the upgrade at ``level``.

    Raises:
        RuleRefused: The expression reads the player or the map, or returns no number.
    """
    bindings = _bindings(lists, place, page, level)

    def thingies(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name not in things:
            raise RuleRefused(f"Thingies({name!r}) is not read")
        return things[name].run(t, i, bindings=bindings)

    def rule(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name not in menagerie:
            raise RuleRefused(f"MenagerieStuff({name!r}) is not read")
        return menagerie[name].run(t, i, bindings=bindings)

    bindings["Thingies(...)"] = thingies
    bindings["MenagerieStuff(...)"] = rule
    # The player's Multikill is none: the number is the upgrade's own.
    bindings["WorkbenchStuff(...)"] = lambda name, *_: (
        0.0 if name == "MultiKillTOTAL" else _refuse(name)
    )
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ReadsSave(f"the fill is {value!r}, not a number")
    return float(value)


def _refuse(name: Any) -> float:
    raise RuleRefused(f"WorkbenchStuff({name!r}) is not read")


def _formula(expression: str, things: Any, place: int) -> str:
    """The fill as arithmetic of the upgrade's level ``L``, where it is one ``Thingies`` number rounded down.

    Raises:
        RuleRefused: The fill is anything else.
    """
    found = ROUNDED.match(expression)
    if found is None:
        raise RuleRefused("the fill is not one rule")
    rule = things[found.group("key")]
    inner = level_formula(
        rule.expression,
        {f"OptionsListAccount[{FIRST_LEVEL + place}]": "L"},
        rule.inputs,
        (int(found.group("t")), int(found.group("i"))),
    )
    return f"floor({inner})"
