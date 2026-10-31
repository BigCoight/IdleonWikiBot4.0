"""Repository kinds written as declarations: a rule on each row of another repository.

A declared repository names its rule and the repository whose rows it runs on, and nothing else::

    class FountainPriceRepo(PricedRepo):
        place = Place("The Caverns", "Fountain")
        priced = Priced(CAVERNS_SHOP_COSTS, "Cost_FountainUPG", over=FountainUpgradeRepo)

The rest is the fact's (:mod:`core.extract.rule_reads`). Where the rule's arguments pick a row of a
section (``HoleFountUPG[t][i]``), a row's arguments are its key's positions, and the source must read
that section; where they pick none, the declaration names the row's fields (``args=``). A stepped
rule's slot is the one save slot it and the rules it calls read by number; where they read several,
the declaration names it by its save name (``slot=``).

The kind's ``build`` is written once, here. The rule runs in the build's environment
(:mod:`repos._core.rule_runs`): the page's input is the only value not read from the game. A row the
rule refuses is reported, naming the term.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from functools import partial
from typing import ClassVar, Literal, Protocol

from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.core.logic.rule_environment import Environment
from idleonwikibot.core.logic.rule_math import MATH
from idleonwikibot.core.logic.run_rule import RuleRefused, exact_levels
from idleonwikibot.facts._core.rules import GameRule, RuleBranch, Rules
from idleonwikibot.facts.plumbing.rules.rule_calls import RULE_CALLS
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RuleAnswers, RulePrice, RuleStep
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides.saves import named_slot
from idleonwikibot.repos._core.rule_runs import environment

#: How a screen draws a rule's figure: the game's own ``Math`` call, by name.
Shown = Literal["round", "floor", "ceil"]

#: The name the loader wires a declared repository's source under.
OVER = "over"

#: What joins the positions of a row's key (``"2:5"`` is group 2, index 5).
KEY_PARTS = ":"


class Rows(Protocol):
    """What a declared repository reads of its source: each row by its key, and the sections it reads."""

    def items(self) -> Sequence[tuple[str, Model]]: ...

    def resolved_sections(self) -> tuple[str, ...]: ...


@dataclass(frozen=True, slots=True)
class Priced:
    """A rule priced on each row of ``over``; ``args`` only where its arguments pick no section row, and
    ``arguments`` the literal ones after the row's.

    Reads:
        A rules fact's rule (``ArcadeCost``) and the repository whose rows it prices (``over``), its arguments from
        each row (``args``).
    Gives:
        The rule's price on each row: a formula the writer publishes (``RulePrice``), held whole where joined
        (``into="cost"``).
    Use when:
        A row's cost or value is a rule the game runs on it, and the page shows the rule's formula.
    Not when:
        The page shows the rule's value at levels (`Stepped`, `Tested`, `At`, `Summed`).
    Example:
        ``Join(Priced(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, args=("index",)), into="cost")``.
    """

    fact: Fact[Rules]
    rule: str
    over: type
    args: tuple[str, ...] | None = None
    #: The page input the formula is written in, as the fact declares it.
    input: str = "L"
    arguments: tuple[float | str, ...] = ()


@dataclass(frozen=True, slots=True)
class Answered:
    """Every pair of arguments a rule answers, each on the row of ``over`` whose own save slot its run reads.

    ``LampBonuses(t, i)`` is group ``t``'s ``i``-th bonus, so much per wish of the wish its code works out: how
    many groups and bonuses there are is where the rule refuses (each argument is counted from 0, the first
    also at each value its code tests it equal to), and whose they are is the slot (the row's ``slot_by``, under
    the one the rule reads at a worked-out index) a run's value moves with. Each answer is the rule written in
    the page input that moves it, named ``L``: whichever slot it reads, it is the row's own count.

    Reads:
        A rules fact's rule that reads a save slot per row, and the rows of ``over`` whose slot it reads.
    Gives:
        Every pair of arguments the rule answers, on the row whose slot its run reads: a table of answers.
    Use when:
        A row's bonus is a rule over several of its own inputs (the Lamp's wishes).
    Not when:
        The rule takes one input (`Stepped`, `Tested`).
    Example:
        ``Join(Answered(BUFF_CAVERN_RULES, "LampBonuses", over=LampWishRepo, slot_by="index"), ...)``.
    """

    fact: Fact[Rules]
    rule: str
    over: type
    slot_by: str


@dataclass(frozen=True, slots=True)
class Stepped:
    """A rule run with one save slot at a step; how far is the page's (``Sampled``).

    With ``over``, the rule runs for each of its rows; without, with ``arguments``. ``slot`` (a save name)
    only where the rule reads several save slots by number and none at an index it works out; ``input``
    where a step sets a page input the fact declares (a count the game keeps outside the save).

    Reads:
        A rules fact's rule and the save slot it reads, set step by step.
    Gives:
        The rule's value at each step of a range the page chooses (`Sampled`).
    Use when:
        A page tabulates a rule over levels, waves or counts the game sets no end to.
    Not when:
        The game tests the input at given values (`Tested`), or a row names the level (`At`).
    Example:
        ``stepped = Stepped(CAVERN_RULES, "HoundNextOpalScoreReq", shown="round")`` (`CavernStepRulesRepo`).
    """

    fact: Fact[Rules]
    rule: str
    over: type | None = None
    args: tuple[str, ...] | None = None
    slot: str | None = None
    shown: Shown | None = None
    arguments: tuple[float | str, ...] = ()
    input: str | None = None
    #: The row field that picks each row's own slot under the one the rule reads at a worked-out index
    #: (an amplifier's level at ``Holes[12][<its index>]``).
    slot_by: str | None = None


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
    Of several, the one read at an index the code works out (its path a prefix of the others').

    Raises:
        RuleRefused: If they read none, or several and none is named.
    """
    if named is not None:
        return named_slot(named)
    found = {(one.attribute, tuple(one.path)) for one in rule.reads.slots}
    todo, seen = list(rule.reads.calls), set[str]()
    while todo:
        call = todo.pop()
        if call in seen or call not in calls:
            continue
        seen.add(call)
        found |= {(one.attribute, tuple(one.path)) for one in calls[call].reads.slots}
        todo.extend(calls[call].reads.calls)
    computed = [one for one in found if any(other[0] == one[0] and other[1][: len(one[1])] == one[1] != other[1]
                                            for other in found)]
    if len(found) != 1 and len(computed) == 1:
        return computed[0]
    if len(found) != 1:
        raise RuleRefused(f"{rule.name} reads {len(found)} save slots by number ({sorted(found)}): declare slot=")
    return found.pop()


class Declared[T: Model](Repository[T]):
    """A repository built from one declaration over the rows of another."""

    @staticmethod
    def wire(kind: type, over: type | None) -> None:
        """Annotate ``kind``'s source as its declaration names it, so the loader builds it first."""
        if over is not None:
            kind.__annotations__ = {**kind.__annotations__, OVER: over}

    @staticmethod
    def fields(row: Model, args: tuple[str, ...]) -> list[float | str]:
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

    over: Rows

    def called(self) -> Mapping[str, RuleBranch]:
        """The branches the build's rules call (``facts/plumbing/rules/rule_calls.py``)."""
        found = self.fact(RULE_CALLS)
        return {} if found is None else found.calls

    def rows(self, rule: GameRule, args: tuple[str, ...] | None, sourced: bool) -> list[tuple[str, list[float | str]]]:
        """Each row's key and the rule's arguments for it; one empty row with no source."""
        if not sourced:
            return [("", [])]
        if args is not None:
            return [(key, Declared.fields(row, args)) for key, row in self.over.items()]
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


class PricedRepo(Declared[RulePrice]):
    """A rule priced on each row of another repository (:class:`Priced`)."""

    priced: ClassVar[Priced]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        Declared.wire(cls, cls.priced.over)

    def build(self) -> None:
        declared = self.priced
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return

        def add(key: str, arguments: list[float | str]) -> None:
            self.add(key, RulePrice(fact=declared.fact.name, rule=declared.rule, arguments=[*arguments, *declared.arguments],
                                    input=declared.input))

        self.each(rule, declared.args, True, add)


class SteppedRepo(Declared[RuleStep]):
    """A rule at each step of a save slot, on each row of another repository (:class:`Stepped`).

    Reads:
        A `Stepped` declaration (``stepped``): one rule and the save slot it steps.
    Gives:
        The rule at each step, the rows a `Sampled` range on a page reads.
    Use when:
        A page tabulates a stepped rule: the repository its `Sampled` runs.
    Not when:
        The rule is priced as one formula (`Priced`) or tested at given values (`Tested`).
    Example:
        ``class HoundOpalScoreRepo(SteppedRepo): stepped = Stepped(CAVERN_RULES, "HoundNextOpalScoreReq",
        shown="round")``.
    """

    stepped: ClassVar[Stepped]
    #: The steps a page samples where the game caps the stepped count (a purchase's last count); None
    #: where the page chooses them (``page_rows``).
    steps: ClassVar[range | None] = None
    #: The build's environment, made on the first step a page asks for.
    _built: Environment | None = None

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        Declared.wire(cls, cls.stepped.over)

    def build(self) -> None:
        declared = self.stepped
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        page_input = declared.input
        self._built = environment(self)
        try:
            if page_input is not None and page_input not in rule.page_inputs:
                raise RuleRefused(f"{rule.name} declares no page input {page_input!r}")
            attribute, path = ("", ()) if page_input else _step_slot(rule, declared.slot, self.called())
        except RuleRefused as error:
            self.refused(rule.name, error)
            return

        rows = dict(self.over.items()) if declared.slot_by is not None else {}

        def add(key: str, arguments: list[float | str]) -> None:
            own = [] if declared.slot_by is None else [int(Declared.fields(rows[key], (declared.slot_by,))[0])]
            self.add(key or declared.rule, RuleStep(
                fact=declared.fact.name, rule=declared.rule, arguments=arguments or list(declared.arguments),
                slot_attribute=attribute, slot_path=[*path, *own], input=page_input, shown=declared.shown))

        self.each(rule, declared.args, declared.over is not None, add)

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
        if row.input is not None:
            value = rule.at(self._built, *row.arguments, **{row.input: step})
        else:
            value = rule.at(self._built.with_slots({(row.slot_attribute, tuple(row.slot_path)): step}), *row.arguments)
        return MATH[self.stepped.shown](value) if self.stepped.shown is not None else value


#: The page input a row's own level or count is written as.
LEVEL = "L"
#: How many values an argument is counted to before a rule that never refuses is refused.
MOST_ANSWERS = bot_parameter(100, why="a bound on counting a rule's arguments: one that answers past it never ends")


class AnsweredRepo(Declared[RuleAnswers]):
    """A rule's answers, each on the row of another repository whose save slot its run reads (:class:`Answered`)."""

    answered: ClassVar[Answered]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        Declared.wire(cls, cls.answered.over)

    def build(self) -> None:
        declared = self.answered
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        built = environment(self)
        found: dict[str, list[RulePrice]] = {}
        try:
            attribute, path = _step_slot(rule, None, self.called())
            slots = {key: int(Declared.fields(row, (declared.slot_by,))[0]) for key, row in self.over.items()}
            for arguments in _answered(rule, built):
                base = rule.at(built, *arguments)
                owner = next((key for key, slot in slots.items()
                              if rule.at(built.with_slots({(attribute, (*path, slot)): 1}), *arguments) != base), None)
                moved = next((name for name in rule.page_inputs if rule.at(built, *arguments, **{name: 1}) != base), None)
                if owner is None or moved is None:
                    raise RuleRefused(f"{rule.name}{arguments} moves with no row's slot or page input")
                found.setdefault(owner, []).append(
                    RulePrice(fact=declared.fact.name, rule=declared.rule, arguments=list(arguments), input=moved,
                              named=None if moved == LEVEL else LEVEL))
        except RuleRefused as error:
            self.refused(rule.name, error)
            return
        for key, answers in found.items():
            self.add(key, RuleAnswers(answers=answers))


def _answered(rule: GameRule, built: Environment) -> list[tuple[int, int]]:
    """Each ``(first, second)`` ``rule`` answers: both counted from 0 until it refuses; a value its code tests the
    first equal to is a branch of its own, which reads no second (run with it at 0)."""
    firsts = _counted(lambda first: rule.at(built, first, 0))
    tested = sorted(exact_levels(rule.expression, rule.inputs[0]) - set(firsts))
    return [(first, second) for first in firsts for second in _counted(partial(rule.at, built, first))] + [
        (first, 0) for first in tested]


def _counted(run: Callable[[int], float]) -> list[int]:
    """0, 1, 2, ... up to the first value ``run`` refuses.

    Raises:
        RuleRefused: If it answers past :data:`MOST_ANSWERS`.
    """
    for count in range(MOST_ANSWERS):
        try:
            run(count)
        except RuleRefused:
            return list(range(count))
    raise RuleRefused(f"the rule answers past {MOST_ANSWERS} values")
