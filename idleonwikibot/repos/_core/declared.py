"""Repository kinds written as declarations: a rule on each row of another repository.

A declared repository names its rule and the repository whose rows it runs on, and nothing else::

    class FountainPriceRepo(PricedRepo):
        place = Place("The Caverns", "Fountain")
        priced = Priced(CAVERNS_SHOP_COSTS, "Cost_FountainUPG", over=FountainUpgradeRepo)

The rest is the fact's (:mod:`core.extract.rule_reads`). Where the rule's arguments pick a row of a section
(``HoleFountUPG[t][i]``), a row's arguments are its key's positions, and the source must read that section;
where they pick none, the declaration names the row's fields (``args=``). A stepped rule's slot is the one
save slot it and the rules it calls read by number; where they read several, the declaration names it by its
save name (``slot=``).

The kind's ``build`` is written once, here. The rule runs in the build's environment (:mod:`repos._core.rule_runs`):
the page's input is the only value not read from the game. A row the rule refuses is reported, naming the term.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from typing import ClassVar, Literal, Protocol

from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.core.logic.rule_environment import Environment, GameValue
from idleonwikibot.core.logic.rule_math import MATH
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts._core.rules import GameRule, RuleBranch, Rules
from idleonwikibot.facts.plumbing.rules.rule_calls import RULE_CALLS
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value
from idleonwikibot.models._core.rule_price import (
    RulePick,
    RulePrice,
    RuleStep,
    RuleTest,
    RuleValue,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KEY_PARTS
from idleonwikibot.repos._core.overrides.saves import named_slot
from idleonwikibot.repos._core.rule_runs import environment

#: How a screen draws a rule's figure: the game's own ``Math`` call, by name.
Shown = Literal["round", "floor", "ceil"]

#: The name the loader wires a declared repository's source under.
OVER = "over"



class Rows(Protocol):
    """What a declared repository reads of its source: each row by its key, and the sections it reads."""

    def items(self) -> Sequence[tuple[str, Model]]: ...

    def resolved_sections(self) -> tuple[str, ...]: ...


@dataclass(frozen=True, slots=True)
class Priced:
    """A rule priced on each row of ``over``; ``args`` only where its arguments pick no section row."""

    fact: Fact[Rules]
    rule: str
    over: type
    args: tuple[str, ...] | None = None
    #: The page input the formula is written in, as the fact declares it.
    input: str = "L"


@dataclass(frozen=True, slots=True)
class Stepped:
    """A rule run with one save slot at a step; how far is the page's (``Sampled``).

    With ``over``, the rule runs for each of its rows. ``slot`` (a save name) only where the rule reads
    more than one save slot by number.
    """

    fact: Fact[Rules]
    rule: str
    over: type | None = None
    args: tuple[str, ...] | None = None
    slot: str | None = None
    shown: Shown | None = None


@dataclass(frozen=True, slots=True)
class Picked:
    """A rule that picks one of the game's named choices, run on each row of ``over``.

    The rule's arms are calls of ``method`` naming the choice (``setAnimation("green")``); each is
    bound to the name it passes. ``terms`` binds each game term the rule reads to a field of the
    row (``("CurrentMap", "map")``); a row with any of them empty has no choice and no row.
    """

    fact: Fact[Rules]
    rule: str
    over: type
    terms: tuple[tuple[str, str], ...]
    method: str


@dataclass(frozen=True, slots=True)
class Tested:
    """A yes-or-no rule run on each row of ``over``, on a fresh account.

    ``terms`` binds each term the rule reads to a field of the row (``("t", "id")``); a row with
    any of them empty has no answer and no row.
    """

    fact: Fact[Rules]
    rule: str
    over: type
    terms: tuple[tuple[str, str], ...]


@dataclass(frozen=True, slots=True)
class Valued:
    """A rule's number on each row of ``over``, on a fresh account; with no ``over``, once.

    ``terms`` binds each term the rule reads to a field of the row (``("t", "set")``), as :class:`Tested` binds them.
    """

    fact: Fact[Rules]
    rule: str
    over: type | None = None
    terms: tuple[tuple[str, str], ...] = ()


def _bound(row: Model, terms: tuple[tuple[str, str], ...]) -> dict[str, GameValue] | None:
    """Each term bound to its field of ``row``; None where any field is empty."""
    bound: dict[str, GameValue] = {}
    for term, name in terms:
        value = field_value(row, name)
        if isinstance(value, (int, float, str)):
            bound[term] = value
    return bound if len(bound) == len(terms) else None


def _wire(kind: type, over: type | None) -> None:
    """Annotate ``kind``'s source as its declaration names it, so the loader builds it first."""
    if over is not None:
        kind.__annotations__ = {**kind.__annotations__, OVER: over}


def _fields(row: Model, args: tuple[str, ...]) -> list[float | str]:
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


def _picked(rule: GameRule) -> tuple[str, list[str]]:
    """The section the rule's arguments pick a row of, and those arguments, outermost first.

    Raises:
        RuleRefused: If they pick none, or are not the rule's first inputs in order.
    """
    found: tuple[str, list[str]] | None = None
    for name, pick in rule.reads.indexes.items():
        order = [*(one for one in pick.path if isinstance(one, str)), name]
        if found is None or len(order) > len(found[1]):
            found = (pick.section, order)
    if found is None:
        raise RuleRefused(f"{rule.name}'s arguments pick no row of a section: declare args=")
    if found[1] != list(rule.inputs[: len(found[1])]):
        raise RuleRefused(f"{rule.name} picks a row by {found[1]}, not by its first inputs {list(rule.inputs)}")
    return found


def _positions(key: str, count: int) -> list[float | str]:
    parts = key.split(KEY_PARTS)
    if len(parts) != count or not all(part.isdigit() for part in parts):
        raise RuleRefused(f"the row key {key!r} is not {count} positions")
    return [int(part) for part in parts]


def _step_slot(rule: GameRule, named: str | None, calls: Mapping[str, RuleBranch]) -> tuple[str, tuple[int, ...]]:
    """The save slot a step of ``rule`` sets: the one it and the rules it calls read by number, or ``named``.

    Raises:
        RuleRefused: If they read none, or several and none is named.
    """
    if named is not None:
        return named_slot(named)
    found = {(one.attribute, tuple(one.path)) for one in rule.reads.slots}
    todo, seen = list(rule.reads.calls), set()
    while todo:
        call = todo.pop()
        if call in seen or call not in calls:
            continue
        seen.add(call)
        found |= {(one.attribute, tuple(one.path)) for one in calls[call].reads.slots}
        todo.extend(calls[call].reads.calls)
    if len(found) != 1:
        raise RuleRefused(f"{rule.name} reads {len(found)} save slots by number ({sorted(found)}): declare slot=")
    return found.pop()


class _Declared[T: Model](Repository[T]):
    """A repository built from one declaration over the rows of another."""

    over: Rows

    def rows(self, rule: GameRule, args: tuple[str, ...] | None, sourced: bool) -> list[tuple[str, list[float | str]]]:
        """Each row's key and the rule's arguments for it; one empty row with no source."""
        if not sourced:
            return [("", [])]
        if args is not None:
            return [(key, _fields(row, args)) for key, row in self.over.items()]
        section, order = _picked(rule)
        if section not in self.over.resolved_sections():
            raise RuleRefused(f"{rule.name} picks rows of {section}, which {type(self.over).__name__} does not read")
        return [(key, _positions(key, len(order))) for key, _row in self.over.items()]

    def each(self, rule: GameRule, args: tuple[str, ...] | None, sourced: bool,
             add: Callable[[str, list[float | str]], None]) -> None:
        """``add`` for every row, reporting a row the rule or its fields refuse."""
        try:
            rows = self.rows(rule, args, sourced)
        except RuleRefused as error:
            self.refused(rule.name, error)
            return
        for key, arguments in rows:
            try:
                add(key, arguments)
            except RuleRefused as error:
                self.refused(f"row {key or rule.name}", error)


class RuleReader(Repository[RulePrice]):
    """Reads rules facts and the build's environment for a page's writer; it builds no rows."""

    def build(self) -> None:
        """No rows: the reader only reads facts."""


class PricedRepo(_Declared[RulePrice]):
    """A rule priced on each row of another repository (:class:`Priced`)."""

    priced: ClassVar[Priced]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        _wire(cls, cls.priced.over)

    def build(self) -> None:
        declared = self.priced
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return

        def add(key: str, arguments: list[float | str]) -> None:
            self.add(key, RulePrice(fact=declared.fact.name, rule=declared.rule, arguments=arguments, input=declared.input))

        self.each(rule, declared.args, True, add)


class SteppedRepo(_Declared[RuleStep]):
    """A rule at each step of a save slot, on each row of another repository (:class:`Stepped`)."""

    stepped: ClassVar[Stepped]
    #: The build's environment, made on the first step a page asks for.
    _built: Environment | None = None

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        _wire(cls, cls.stepped.over)

    def build(self) -> None:
        declared = self.stepped
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        self._built = environment(self)
        try:
            attribute, path = _step_slot(rule, declared.slot, self.called())
        except RuleRefused as error:
            self.refused(rule.name, error)
            return

        def add(key: str, arguments: list[float | str]) -> None:
            self.add(key or declared.rule, RuleStep(fact=declared.fact.name, rule=declared.rule, arguments=arguments,
                                                    slot_attribute=attribute, slot_path=list(path), shown=declared.shown))

        self.each(rule, declared.args, declared.over is not None, add)

    def called(self) -> Mapping[str, RuleBranch]:
        """The branches the build's rules call (``facts/plumbing/rules/rule_calls.py``)."""
        found = self.fact(RULE_CALLS)
        return {} if found is None else found.calls

    def value_at(self, row: RuleStep, step: int) -> float:
        """``row``'s rule with its slot at ``step``, as the screen draws it.

        Raises:
            RuleRefused: If the rule reads a term no kind answers.
        """
        rule = self.rule(self.stepped.fact, self.stepped.rule)
        if rule is None:
            raise RuleRefused(f"{self.stepped.fact.name} is missing from this build")
        if self._built is None:
            self._built = environment(self)
        value = rule.at(self._built.with_slots({(row.slot_attribute, tuple(row.slot_path)): step}), *row.arguments)
        return MATH[self.stepped.shown](value) if self.stepped.shown is not None else value


class PickedRepo(_Declared[RulePick]):
    """A rule's choice on each row of another repository (:class:`Picked`)."""

    picked: ClassVar[Picked]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        _wire(cls, cls.picked.over)

    def build(self) -> None:
        declared = self.picked
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        for key, row in self.over.items():
            bound = _bound(row, declared.terms)
            if bound is None:
                continue
            try:
                picked = rule.pick(declared.method, bound)
            except RuleRefused as error:
                self.refused(f"row {key}", error)
                continue
            self.add(key, RulePick(fact=declared.fact.name, rule=declared.rule, row=key, picked=picked))


class TestedRepo(_Declared[RuleTest]):
    """A yes-or-no rule's answer on each row of another repository (:class:`Tested`)."""

    tested: ClassVar[Tested]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        _wire(cls, cls.tested.over)

    def build(self) -> None:
        declared = self.tested
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        built = environment(self)
        for key, row in self.over.items():
            bound = _bound(row, declared.terms)
            if bound is None:
                continue
            try:
                holds = rule.holds(built, bound)
            except RuleRefused as error:
                self.refused(f"row {key}", error)
                continue
            self.add(key, RuleTest(fact=declared.fact.name, rule=declared.rule, row=key, holds=holds))


class ValuedRepo(_Declared[RuleValue]):
    """A rule's number on each row of another repository, or once (:class:`Valued`); run with the save
    slots :meth:`given` sets, none by default (a case a page shows, such as an item owned)."""

    valued: ClassVar[Valued]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        _wire(cls, cls.valued.over)

    def build(self) -> None:
        declared = self.valued
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        built = environment(self).with_slots(self.given())
        none: dict[str, GameValue] = {}
        rows = [(declared.rule, none)] if declared.over is None else [
            (key, bound) for key, row in self.over.items() if (bound := _bound(row, declared.terms)) is not None]
        for key, terms in rows:
            try:
                value = rule.number(built, terms)
            except RuleRefused as error:
                self.refused(f"row {key}", error)
                continue
            self.add(key, RuleValue(fact=declared.fact.name, rule=declared.rule, row=key, value=value))

    def given(self) -> Mapping[tuple[str, tuple[int | str, ...]], GameValue]:
        return {}
