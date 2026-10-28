"""Repository kinds written as declarations: a rule on each row of another repository.

A declared repository names its rule and where its rows come from, and nothing else::

    class FountainPriceRepo(PricedRepo):
        place = Place("The Caverns", "Fountain")
        priced = Priced(CAVERNS_SHOP_COSTS, "Cost_FountainUPG", over=FountainUpgradeRepo, args=("group", "index"))

The kind's ``build`` is written once, here. The rule runs in the build's environment
(:mod:`repos._core.rule_runs`): the page's input is the only value not read from the game. A row the
rule refuses is reported, naming the term.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import ClassVar, Literal, Protocol

from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.core.logic.run_rule import MATH, RuleRefused
from idleonwikibot.facts.rules import GameRule, Rules
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RulePrice, RuleStep
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.rule_runs import environment, named_slots

#: The page input a priced row's first value is read at: the first level, no points yet.
FIRST = bot_parameter(0, why="where a priced row's own value is read: the input's start, level 0")

#: How a screen draws a rule's figure: the game's own ``Math`` call, by name.
Shown = Literal["round", "floor", "ceil"]

#: The name the loader wires a declared repository's source under.
OVER = "over"


class Rows(Protocol):
    """What a declared repository reads of its source: each row by its key."""

    def items(self) -> Sequence[tuple[str, Model]]: ...


@dataclass(frozen=True, slots=True)
class Priced:
    """A rule priced on each row of ``over``: its arguments are the row's ``args`` fields, in order."""

    fact: Fact[Rules]
    rule: str
    over: type
    args: tuple[str, ...]
    #: The page input the formula is written in, as the fact declares it.
    input: str = "L"


@dataclass(frozen=True, slots=True)
class Stepped:
    """A rule run at each of ``steps``, with the save slot the save indexes name ``slot`` at the step.

    With ``over``, the rule runs for each of its rows, its arguments the row's ``args`` fields.
    """

    fact: Fact[Rules]
    rule: str
    slot: str
    steps: range
    over: type | None = None
    args: tuple[str, ...] = ()
    shown: Shown | None = None


def _wire(kind: type, over: type | None) -> None:
    """Annotate ``kind``'s source as its declaration names it, so the loader builds it first."""
    if over is not None:
        kind.__annotations__ = {**kind.__annotations__, OVER: over}


def _arguments_of(row: Model, args: tuple[str, ...]) -> list[float | str]:
    """A row's ``args`` fields, in order, as a rule takes them.

    Raises:
        RuleRefused: If a field holds anything but a number or text.
    """
    held = row.model_dump()
    found: list[float | str] = []
    for name in args:
        value = held[name]
        if isinstance(value, bool) or not isinstance(value, int | float | str):
            raise RuleRefused(f"the row's {name} is {value!r}, not a number or text a rule takes")
        found.append(value)
    return found


class _Declared[T: Model](Repository[T]):
    """A repository built from one declaration over the rows of another."""

    over: Rows

    def rows(self, args: tuple[str, ...], sourced: bool) -> list[tuple[str, list[float | str]]]:
        """Each row's key and its ``args`` fields, in order; one empty row with no source."""
        if not sourced:
            return [("", [])]
        return [(key, _arguments_of(row, args)) for key, row in self.over.items()]

    def each(self, rule: GameRule, args: tuple[str, ...], sourced: bool, add: Callable[[str, list[float | str]], None]) -> None:
        """``add`` for every row, reporting a row the rule or its fields refuse."""
        try:
            rows = self.rows(args, sourced)
        except RuleRefused as error:
            self.refused(rule.name, error)
            return
        for key, arguments in rows:
            try:
                add(key, arguments)
            except RuleRefused as error:
                self.refused(f"row {key or rule.name}", error)


class PricedRepo(_Declared[RulePrice]):
    """A rule priced on each row of another repository (:class:`Priced`)."""

    priced: ClassVar[Priced]

    def __init_subclass__(cls, **kwargs: object) -> None:
        super().__init_subclass__()
        _wire(cls, cls.priced.over)

    def build(self) -> None:
        declared = self.priced
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        built = environment(self)

        def add(key: str, arguments: list[float | str]) -> None:
            first = rule.at(built, *arguments, **{declared.input: FIRST})
            self.add(key, RulePrice(fact=declared.fact.name, rule=declared.rule, arguments=arguments,
                                    input=declared.input, first=first))

        self.each(rule, declared.args, True, add)


class SteppedRepo(_Declared[RuleStep]):
    """A rule at each step of a save slot, on each row of another repository (:class:`Stepped`)."""

    stepped: ClassVar[Stepped]

    def __init_subclass__(cls, **kwargs: object) -> None:
        super().__init_subclass__()
        _wire(cls, cls.stepped.over)

    def build(self) -> None:
        declared = self.stepped
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        built = environment(self)
        shown = MATH[declared.shown] if declared.shown is not None else float

        def add(key: str, arguments: list[float | str]) -> None:
            for step in declared.steps:
                value = rule.at(built.with_slots(named_slots({declared.slot: step})), *arguments)
                self.add(f"{key}:{step}" if key else str(step), RuleStep(arguments=arguments, step=step, value=shown(value)))

        self.each(rule, declared.args, declared.over is not None, add)
