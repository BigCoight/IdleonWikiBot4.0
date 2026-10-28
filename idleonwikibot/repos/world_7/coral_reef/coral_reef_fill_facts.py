"""What the Coral Reef screen fills each coral's description marks with."""

from __future__ import annotations

from functools import partial
from typing import Any

from idleonwikibot.core.logic.run_rule import ReadsSave, RuleRefused, run_rule
from idleonwikibot.facts.world_7.coral_reef.coral_fills import CORAL_FILLS
from idleonwikibot.facts.world_7.coral_reef.coral_share_rules import CORAL_SHARE_RULES
from idleonwikibot.models._core.common.level_curve import fit_level_curve
from idleonwikibot.models.world_7.coral_reef.coral_reef_fill import CoralReefFill
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: What a coral's fill may add to the coral's own share, read from a save and
#: held at none, as every table leaves out what other systems add: the
#: Clamworks bonus, the Minehead opponent's daily bubble levels, the
#: Meritocracy multiplier.
HELD_AT_NONE = ("Minehead(...)", "Summoning2(...)")
THINGIES_AT_NONE = frozenset({"ClamWorkBonus"})

#: Where the game keeps each coral's level: ``Spelunk[13][coral]``.
LEVELS = "Spelunk[13]"

#: The levels a fill is run at to tell whether it is so much per level.
TRIED = bot_parameter((1, 2, 3, 7), why="a bound, step or probe of the bot's own search, not a value of the game")


def per_level(expression: str, coral: int) -> float | None:
    """The amount per level where the fill is the level times a constant, else None.

    Run with only the coral's own level bound: a fill that reads anything else
    is refused, and that is None too.
    """
    found = []
    for level in TRIED:
        levels = [0] * (coral + 1)
        levels[coral] = level
        try:
            value = run_rule(expression, bindings={LEVELS: levels})
        except RuleRefused:
            # Probe: only a fill of the level alone has an amount per level; the full curve's refusal is reported.
            return None
        if isinstance(value, bool) or not isinstance(value, int | float):
            return None
        found.append(float(value) / level)
    return found[0] if found[0] and all(one == found[0] for one in found) else None


def _share(expression: str, rules: Any, coral: int, level: int) -> float:
    """The fill with the coral at ``level`` and every other system's share at none.

    Raises:
        RuleRefused: The fill reads something else, or returns no number.
    """
    levels = [0] * (coral + 1)
    levels[coral] = level
    bindings: dict[str, Any] = {LEVELS: levels, **dict.fromkeys(HELD_AT_NONE, lambda *_: 0)}

    def thingies(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name in THINGIES_AT_NONE:
            return 0
        if rules is None or name not in rules:
            raise RuleRefused(f"Thingies({name!r}) is not held")
        return rules[name].run(t, i, bindings=bindings)

    bindings["Thingies(...)"] = thingies
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ReadsSave(f"the fill is {value!r}, not a number")
    return float(value)


class CoralReefFillFacts(Repository[CoralReefFill]):
    """One row per mark the screen fills, keyed ``<coral>:<mark>``.

    ``per_level`` is set where the fill is the coral's level times a constant
    and reads nothing else; ``curve`` is the fill's own share as a curve of the
    coral's level, with what other systems add held at none.
    """
    place = Place("Coral Reef")

    def build(self) -> None:
        fact = self.fact(CORAL_FILLS)
        if fact is None:
            return
        shares = self.rules(CORAL_SHARE_RULES)
        for coral, marks in fact.fills.items():
            for mark, expression in marks.items():
                at = int(coral)
                try:
                    curve = fit_level_curve(partial(_share, expression, shares, at))
                except RuleRefused as error:
                    self.refused(f"coral {at} {mark}", error)
                    curve = None
                self.add(f"{at}:{mark}", CoralReefFill(
                    coral=at, mark=mark, expression=expression, per_level=per_level(expression, at),
                    curve=curve,
                ))
