"""A row's declared cost (``Meta.costs``) read and drawn: one source for the page's own table, the changelog and History.

A cost is worked out from the row alone, by the rule its build had (``overrides/tables/cost_rules``). A
build whose rule is not known has no formula: its cost is drawn as its parts in words, with no total.
"""

from __future__ import annotations

import ast
import math
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from decimal import Decimal
from string import ascii_lowercase

from idleonwikibot.core.diff.presentation.words import words
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.cost_formula import at, check, folded, number, total
from idleonwikibot.core.wiki.curves import readable
from idleonwikibot.core.wiki.fact_missing import FactMissing
from idleonwikibot.core.wiki.rule_formula import CostRead
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.cost import PLACE, Cost
from idleonwikibot.models._core.field_reads import field_value
from idleonwikibot.models.overrides.tables.cost_rules import CostRulesFile
from idleonwikibot.overrides.constants import bot_parameter, wiki_choice
from idleonwikibot.repos._core.overrides.files import override_file

#: The levels a cost with no last level is compared at, those a float can hold.
COMPARED_AT = wiki_choice((10, 100), why="an early level and a late one, where a change of growth shows")
#: From here a formula's number is written by the wiki's own notation.
LONG = wiki_choice(100_000, why="six digits and more read quicker in the game's notation")
#: A number with more places than this was worked out, and is written to six figures.
DECIMALS = wiki_choice(4, why="the game's own columns hold four places at most")
#: From here a float's last digits are not the game's: six figures are kept, as of a fraction, twice what the notation shows.
EXACT = wiki_choice(10**15, why="a float holds every whole number below about nine times this")
#: From here a row's last level says it has none: the game's own test is ``> 998``, and it writes 999, 9999 or 99999.
ENDLESS = bot_parameter(999, why="the game's own test for an upgrade without a last level")
#: The levels a declared cost is compared with the build's own rule at.
AGREED_AT = bot_parameter((0, 1, 25, 100), why="the first two, one between and a late one")

#: What each bracket does to how deep a formula's text is.
_DEPTH = {"(": 1, ")": -1}
_LEVEL = re.compile(r"\bL\b")
_BUILD = re.compile(r"\d+(?:\.\d+){1,2}[a-z]?")
_NUMBER = re.compile(r"(?<![\w.^|])\d+(?:\.\d+)?(?![\w.])")


def build_place(label: str) -> tuple[int, int, int, str]:
    """A build's place among the builds, from its label: 0.2.41 comes before 1.00, 1.22 before 1.22a.

    Raises:
        ValueError: The label is no build's.
    """
    if _BUILD.fullmatch(label) is None:
        raise ValueError(f"{label!r} is no build's label")
    figures = label.rstrip(ascii_lowercase)
    major, minor, patch, *_ = f"{figures}.0".split(".")
    return int(major), int(minor), int(patch), label.removeprefix(figures)


def declarer(model: type[Model], cost: Cost) -> type[Model]:
    """The model whose ``Meta`` declares the cost: ``model``, or the one it takes it from."""
    return [one for one in model.__mro__ if issubclass(one, Model) and cost in one.meta_options.costs][-1]


def rule_on(model: type[Model], cost: Cost, build: str | None) -> str | None:
    """The cost's formula on a build (``None`` is the build being read), or ``None`` where it is not known."""
    if build is None or cost.held is not None:
        return cost.formula
    held, here = override_file(CostRulesFile), build_place(build)
    key = (declarer(model, cost).__name__, cost.label)
    if any(build_place(one.since) <= here for one in held.cost if (one.model, one.label) == key):
        return cost.formula
    return next((one.formula for one in held.earlier if (one.model, one.label) == key
                 and build_place(one.since) <= here <= build_place(one.until)), None)


@dataclass(frozen=True)
class Priced:
    """One row's cost: its formula on ``L``, and its total over every level where it has a last one."""

    formula: str
    levels: int | None = None

    @property
    def total(self) -> float | None:
        return None if self.levels is None else total(self.formula, 0, self.levels)


def _figures(values: Mapping[str, object], names: tuple[str, ...]) -> dict[str, str] | None:
    """Each named field as the calculator reads it, or ``None`` where one holds no number."""
    out: dict[str, str] = {}
    for name in names:
        try:
            out[name] = number(float(str(values.get(name))))
        except ValueError:
            return None
    return out


def priced(cost: Cost, values: Mapping[str, object], rule: str) -> Priced | None:
    """The cost of a row whose fields hold ``values``, by ``rule``; ``None`` where a field it needs holds no number."""
    if cost.held is not None:
        held = values.get(cost.held)
        return Priced(check(folded(held)), _most(cost, values)) if isinstance(held, str) and held else None
    figures = _figures(values, (*(one for one in cost.parts if one != cost.paid_in), *((PLACE,) if cost.placed else ())))
    if figures is None:
        return None
    return Priced(check(folded(cost.written(figures, rule))), _most(cost, values))


def _most(cost: Cost, values: Mapping[str, object]) -> int | None:
    """The row's last level, or ``None`` where it has none."""
    most = values.get(cost.levels) if cost.levels else None
    return int(most) if isinstance(most, int | float) and most < ENDLESS else None


def price_of(row: Model, label: str = "", place: int | None = None) -> Priced:
    """A model's cost on the build being read (its first, or the one labelled ``label``): what its page publishes.

    Args:
        place: The row's place in its table, for a cost that follows it.

    Raises:
        ValueError: The model declares no such cost, or a field it needs holds no number.
    """
    cost = next((one for one in type(row).meta_options.costs if label in ("", one.label)), None)
    found = None if cost is None else priced(
        cost, {**{name: field_value(row, name) for name in type(row).model_fields}, PLACE: place}, cost.formula)
    if found is None:
        raise ValueError(f"{type(row).__name__} {row.render()}: no cost to work out")
    return found


def agreed(read: CostRead, source: Source, row: Model, arguments: Sequence[object], bindings: Mapping[str, object]) -> str:
    """A row's declared cost, once the build's own rule (``read``, on ``arguments``) gives the same price at :data:`AGREED_AT`.

    Raises:
        FactMissing: The build's rule prices a level otherwise: the declared cost is an older build's.
    """
    ruled, declared = read.price(source, arguments, bindings), price_of(row).formula
    for level in AGREED_AT:
        game, ours = ruled.at(level), at(declared, level)
        if not math.isclose(ours, game, rel_tol=1e-9):
            raise FactMissing(f"{read.name}: the declared cost is {ours} at level {level}, the game's {game}")
    return declared


def _powers(text: str) -> str:
    """Each ``pow(a, b)`` as ``a^b``, however deep, a part that is a sum or a product in brackets."""
    before, called, inside = text.rpartition("pow(")
    if not called:
        return text
    depth, commas = 0, list[int]()
    for end, char in enumerate(inside):
        depth += _DEPTH.get(char, 0)
        if char == "," and not depth:
            commas.append(end)
        if depth < 0:
            base, exponent = inside[:commas[0]], inside[commas[0] + 1:end].strip()
            return _powers(f"{before}{_grouped(base)}^{_grouped(exponent)}{inside[end + 1:]}")
    raise ValueError(f"{text!r}: a bracket is never closed")


def _grouped(part: str) -> str:
    called = re.fullmatch(r"\w+\([^()]*(?:\([^()]*\)[^()]*)*\)", part)
    return part if called or not re.search(r"[ ^]", part) else f"({part})"


def _notated(found: re.Match[str]) -> str:
    """A long number in the wiki's notation, in brackets where it is raised to a power: ``(1 Q)^Level``."""
    if float(found[0]) < LONG:
        return found[0] if len(found[0].partition(".")[2]) <= DECIMALS else format(Decimal(f"{float(found[0]):.6g}"), "f")
    amount = _amount(float(found[0]))
    return f"({amount})" if found.string.startswith("^", found.end()) else amount


def said(formula: str) -> str:
    """A cost's formula as a reader follows it: ``100 × 1.92^Level``. The rounding of the whole is left out, and a
    price that turns at a level says both: ``2 below level 3, then 49.6 × 1.13^Level``."""
    whole = next((formula.removeprefix(one).removesuffix(")") for one in ("floor(", "jsround(")
                  if formula.startswith(one) and _closes(formula)), formula)
    turn = ast.parse(whole, mode="eval").body
    if isinstance(turn, ast.Call) and ast.unparse(turn).startswith("ifless(L, "):
        _, level, first, then = map(ast.unparse, turn.args)
        return f"{said(first)} below level {level}, then {said(then)}"
    return _NUMBER.sub(_notated, readable(_powers(whole), "Level"))


def _closes(formula: str) -> bool:
    """Whether the bracket the formula's first call opens is closed by its last character."""
    depth = 0
    for at_, char in enumerate(formula):
        depth += _DEPTH.get(char, 0)
        if char == ")" and depth == 0:
            return at_ == len(formula) - 1
    return False


def _amount(value: float) -> str:
    figure = Decimal(f"{value:.6g}") if abs(value) >= EXACT or not float(value).is_integer() else Decimal(number(value))
    return template.inline("Numdisplay", format(figure, "f"))


def drawn(model: type[Model], cost: Cost, values: Mapping[str, Json], build: str, paid: str) -> str:
    """One side of a cost: what is paid (``paid``, already drawn) times its formula, and beneath it the total to the
    most levels, or the cost at each of :data:`COMPARED_AT`. A price paid once, or for one level, is its amount alone. ``""`` where the row does not hold it."""
    rule = rule_on(model, cost, build)
    if rule is None or (cost.placed and values.get(PLACE) is None):
        parts = [f"{words(name).lower()} {values[name]}" for name in cost.parts
                 if name != cost.paid_in and name not in model.declared("hide") and values.get(name) is not None]
        return (f"{paid}: " if paid else "") + ", ".join(parts)
    found = priced(cost, values, rule)
    if found is None:
        return ""
    times = f"{paid} × " if paid else ""
    if _LEVEL.search(found.formula) is None or found.levels == 1:
        return f"{times}{_amount(at(found.formula, 0))}"
    summed = found.total
    if found.levels == 0:
        return f"{times}<code>{said(found.formula)}</code>"
    beneath = [f"'''Total to max:''' {_amount(summed)}"] if summed is not None else [
        f"'''At level {level}:''' {_amount(value)}" for level in COMPARED_AT
        if math.isfinite(value := at(found.formula, level))]
    return "<br>".join((f"{times}<code>{said(found.formula)}</code>", *beneath, *((cost.note,) if cost.note else ())))
