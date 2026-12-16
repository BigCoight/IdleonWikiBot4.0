"""The number inside a screen's fill: the expression with the game's display formatting taken off.

A screen writes a number into text through its formatting: ``"" + value``,
``CommaNotation(value)``, ``NotateNumber(value, "Small")``, and for a
multiplier ``replace("" + NotateNumber(value, "MultiplierInfo"), "#", "")``,
which writes ``1.50`` for 1.5. None of it changes the value, so a repository
that runs a fill to read its curve runs the value inside. A unit written after
the number (``+ "x"``, ``+ "%"``) is kept apart: :func:`number_and_unit`.

A fill that picks a word from a list by the upgrade's level
(``"1.0 1.2 1.4 ... 8".split(" ")[UpgradeQTY(12)] + "x"``) is a list, not a
curve: :func:`level_list` reads it.

**A fill that writes words is not unwrapped**: ``"You have: " + ...`` and a
choice between two texts stay as they are, and running them gives no number.
Such a fill is cut into its pieces by :func:`pieces`, and a piece that names an
entry of a list by an upgrade's level is read by :func:`list_entry`.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

from idleonwikibot.core.logic import new_account
from idleonwikibot.core.logic.rule_environment import Branch, Path
from idleonwikibot.core.logic.run_rule import PlayerState, ReadsSave, RuleRefused
from idleonwikibot.facts._core.rules import GameRule, Rules
from idleonwikibot.models._core.common.level_curve import LevelCurve, fit_level_curve
from idleonwikibot.repos._core.rule_runs import ReadsFacts, environment

if TYPE_CHECKING:
    from idleonwikibot.repos._core.base import AnyRepository

#: The multiplier's formatting, around the value: a whole expression only.
MULTIPLIER = re.compile(r'^\w+\.replace\(""\+\w+\._customBlock_NotateNumber\((?P<value>.*),"MultiplierInfo"\),"#",""\)$')

#: Formatting blocks a fill wraps a value in; bound to hand the value back.
FORMATTING: dict[str, Any] = {
    "CommaNotation(...)": lambda value, *_: value,
    "NotateNumber(...)": lambda value, *_: value,
}

#: The same blocks, by name, for a fill run in the rule environment (:func:`fill_at`).
FORMATTED = frozenset({"CommaNotation", "NotateNumber"})


#: A unit written after the number: ``... + "x"``.
UNIT = re.compile(r'^(?P<value>.*)\+"(?P<unit>[x%])"$')

#: A word picked from a list by an upgrade's level, and the unit after it.
LIST = re.compile(r'^"(?P<words>[^"]*)"\.split\(" "\)\[0\|\w+\._customBlock_\w+\("UpgradeQTY",(?P<row>\d+),0\)\]'
                  r'(?:\+"(?P<unit>[^"]*)")?$')


def number_part(expression: str) -> str:
    """The value a fill writes, without ``"" +`` in front or a multiplier's formatting around it."""
    return number_and_unit(expression)[0]


def number_and_unit(expression: str) -> tuple[str, str]:
    """The value a fill writes and the unit it writes after it (``x``, ``%``, or nothing)."""
    plain, unit = expression.removeprefix('""+'), ""
    written = UNIT.match(plain)
    if written:
        plain, unit = written.group("value"), written.group("unit")
    found = MULTIPLIER.match(plain)
    return (found.group("value") if found else plain), unit


def level_list(expression: str) -> tuple[list[str], str, int] | None:
    """The words a list fill picks by level, its unit, and the upgrade whose level picks; or None."""
    found = LIST.match(expression)
    if found is None:
        return None
    return found.group("words").split(" "), found.group("unit") or "", int(found.group("row"))


#: An entry of a game list picked by an upgrade's level, its commas perhaps
#: replaced: ``replace("" + h.string(CustomLists.h.Research[9][Research[8][2] + 1 | 0]), ",", "x")``.
ENTRY = re.compile(
    r'^(?:\w+\.replace\()?""\+h\.string\(a\.engine\.getGameAttribute\("CustomLists"\)\.h\.(?P<section>\w+)\[(?P<index>\d+)\]'
    r'\[c\.asNumber\(a\.engine\.getGameAttribute\("Research"\)\[8\]\[(?P<row>\d+)\]\)(?P<next>\+1)?\|0\]\)'
    r'(?:,"(?P<old>[^"]*)","(?P<new>[^"]*)"\))?$'
)


def pieces(expression: str) -> list[str]:
    """``expression`` split at the ``+`` outside brackets and strings: the pieces a text is joined from."""
    out, depth, start, quoted = [], 0, 0, False
    for at, char in enumerate(expression):
        if char == '"':
            quoted = not quoted
        elif not quoted:
            if char in "([":
                depth += 1
            elif char in ")]":
                depth -= 1
            elif char == "+" and depth == 0:
                out.append(expression[start:at])
                start = at + 1
    out.append(expression[start:])
    return out


def list_entry(piece: str) -> dict[str, Any] | None:
    """The list a piece picks from by an upgrade's level; None if it picks from none.

    ``section`` and ``index`` name the list, ``row`` the upgrade whose level
    picks, ``next`` whether the entry is the next level's, and ``replace`` the
    characters the screen swaps in it (``(",", "x")``).
    """
    found = ENTRY.match(piece)
    if found is None:
        return None
    return {
        "section": found.group("section"),
        "index": int(found.group("index")),
        "row": int(found.group("row")),
        "next": found.group("next") is not None,
        "replace": (found.group("old"), found.group("new")) if found.group("old") is not None else None,
    }


@dataclass(frozen=True)
class Fitted:
    """What one fill gives: its curve, or what the screen shows instead, and the new-account reads it made."""

    curve: LevelCurve | None
    #: What the screen shows where the fill reads the player's own state (a :class:`ReadsSave`).
    shows: str | None
    #: The save reads it took at a new account's value (``Spelunk[52]``).
    filled: tuple[str, ...]


def fitted(repo: AnyRepository, what: str, value_at: Callable[[int], float]) -> Fitted:
    """The curve ``value_at`` lies on as the level rises; a broken read is reported as ``what``.

    A :class:`ReadsSave` is the row's own answer and is kept as what the screen
    shows; any other refusal is reported through ``Repository.refused``.
    """
    with new_account.recording() as filled:
        try:
            return Fitted(fit_level_curve(value_at), None, tuple(filled))
        except ReadsSave as error:
            return Fitted(None, error.shows, tuple(filled))
        except RuleRefused as error:
            repo.refused(what, error)
            return Fitted(None, None, tuple(filled))


def fill_at(repository: ReadsFacts, expression: str, slot: tuple[str, Path], states: Mapping[str | tuple[str, Path], PlayerState],
            rules: Rules | None = None, others: tuple[Path, ...] = ()) -> Callable[[int], float]:
    """A screen fill's value with the save ``slot`` at each level, run in ``repository``'s build.

    Every call is answered by its stored rule or one of ``rules``' (the screen's own block); every other slot under each of ``others`` reads
    none (the other upgrades' levels, every marble); a term in ``states`` is the player's own readout
    (:class:`ReadsSave`)."""
    rule = GameRule(name="screen fill", inputs=(), statements=(), expression=number_part(expression))
    calls: dict[str, Branch] = {} if rules is None else {f"{rules.block}.{key}": one for key, one in rules.all().items()}
    built = environment(repository).with_states(states).with_calls(calls).with_passes(FORMATTED)
    if others:
        built = built.with_slots({slot: 0} | {(slot[0], path): 0 for path in others})
    return lambda level: rule.at(built.with_slots({slot: level}))


def curves_from_fills(rows: Iterable[Any], fills: Iterable[Any]) -> None:
    """Set each row's ``dollar_curve`` from the screen fill at its place among ``rows``."""
    held = {int(one.row): one for one in fills}
    for at, one in enumerate(rows):
        found = held.get(at)
        if found is None:
            continue
        one.dollar_curve = found.curve
