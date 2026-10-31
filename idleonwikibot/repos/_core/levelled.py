"""Declared repositories that run a rule over levels: summed up to a row's bound (a cost to max), at a
level each row holds, and at each level the rule's code tests on its own.

Each is a declaration, as `Priced` and `Stepped` are (:mod:`repos._core.declared`); the kind's ``build``
is written once, here. The rule runs in the build's environment with only the page's inputs passed.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import ClassVar

from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.core.logic.rule_math import MATH
from idleonwikibot.core.logic.run_rule import RuleRefused, exact_levels
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.models._core.rule_price import RuleTested, RuleTotal
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared import Declared, Shown
from idleonwikibot.repos._core.rule_runs import environment


@dataclass(frozen=True, slots=True)
class Summed:
    """A rule summed over its page input ``input`` from 0 up to each row's ``upto`` field, on each row of
    ``over``; ``page`` sets the rule's other page inputs (a stamp past its floor).

    Reads:
        A rules fact's rule, the repository whose rows it runs on and the field each row's sum runs to.
    Gives:
        The rule summed from 0 up to each row's ``upto`` (a cost to max).
    Use when:
        A page shows a total over levels the row bounds.
    Not when:
        The page shows the value at one level (`At`) or a formula (`Priced`).
    Example:
        ``COST_TO_MAX = Summed(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, upto="max_level",
        args=("index",))``.
    """

    fact: Fact[Rules]
    rule: str
    over: type
    upto: str
    args: tuple[str, ...] | None = None
    input: str = "L"
    page: Mapping[str, float] = field(default_factory=dict[str, float])


@dataclass(frozen=True, slots=True)
class At:
    """A rule on each row of ``over``, with its page input ``input`` at the row's ``at`` field where one is
    named; ``page`` sets the rule's other page inputs.

    Reads:
        A rules fact's rule, the repository whose rows it runs on and the field naming each row's input.
    Gives:
        The rule's value on each row at that row's own level.
    Use when:
        A row shows the rule at a level it holds (its maximum).
    Not when:
        The level is the page's choice (`Stepped`), or every level matters (`Summed`).
    Example:
        ``At(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopBonusRepo, at="max_level", args=("index",))``.
    """

    fact: Fact[Rules]
    rule: str
    over: type
    at: str | None = None
    args: tuple[str, ...] | None = None
    input: str = "L"
    page: Mapping[str, float] = field(default_factory=dict[str, float])
    #: The literal arguments after the row's.
    arguments: tuple[float | str, ...] = ()
    shown: Shown | None = None


@dataclass(frozen=True, slots=True)
class Tested:
    """A rule at each value its code tests the page input ``input`` equal to, run with ``arguments``;
    each row keyed by the value plus ``offset``. ``page`` sets the rule's other page inputs.

    Reads:
        A rules fact's rule and the values its code tests its input against.
    Gives:
        One row per tested value, the rule's value there.
    Use when:
        The game branches on given values of the input (the arcade's levels past the gold balls).
    Not when:
        The input runs over a range (`Stepped`).
    Example:
        ``tested = Tested(ARCADE_BONUS, "ArcadeBonus", arguments=(FIRST,))`` (`ArcadeLevelBonusRepo`).
    """

    fact: Fact[Rules]
    rule: str
    arguments: tuple[float | str, ...] = ()
    input: str = "L"
    offset: int = 0
    page: Mapping[str, float] = field(default_factory=dict[str, float])


class SummedRepo(Declared[RuleTotal]):
    """A rule summed over its page input on each row of another repository (:class:`Summed`)."""

    summed: ClassVar[Summed]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        Declared.wire(cls, cls.summed.over)

    def build(self) -> None:
        declared = self.summed
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        built, rows = environment(self), dict(self.over.items())

        def add(key: str, arguments: list[float | str]) -> None:
            upto = Declared.fields(rows[key], (declared.upto,))[0]
            if not isinstance(upto, int | float):
                raise RuleRefused(f"the row's {declared.upto} is {upto!r}, not a number")
            total = sum(rule.at(built, *arguments, **{declared.input: level}, **declared.page) for level in range(int(upto)))
            self.add(key, RuleTotal(total=total))

        self.each(rule, declared.args, True, add)


class TestedRepo(Repository[RuleTested]):
    """A rule at each value its code tests its page input equal to (:class:`Tested`)."""

    tested: ClassVar[Tested]

    def build(self) -> None:
        declared = self.tested
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        try:
            term = rule.page_inputs.get(declared.input)
            if term is None:
                raise RuleRefused(f"{rule.name} declares no page input {declared.input!r}")
            built = environment(self)
            for level in sorted(exact_levels(rule.expression, term)):
                value = rule.at(built, *declared.arguments, **{declared.input: level}, **declared.page)
                self.add(str(level + declared.offset), RuleTested(level=level + declared.offset, value=value))
        except RuleRefused as error:
            self.refused(rule.name, error)


class AtRepo(Declared[RuleTested]):
    """A rule on each row of another repository at a level the row holds (:class:`At`)."""

    at_level: ClassVar[At]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        Declared.wire(cls, cls.at_level.over)

    def build(self) -> None:
        declared = self.at_level
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        built, rows = environment(self), dict(self.over.items())

        def add(key: str, arguments: list[float | str]) -> None:
            level = 0 if declared.at is None else Declared.fields(rows[key], (declared.at,))[0]
            if not isinstance(level, int | float):
                raise RuleRefused(f"the row's {declared.at} is {level!r}, not a number")
            page = {**declared.page, **({} if declared.at is None else {declared.input: level})}
            value = rule.at(built, *arguments, *declared.arguments, **page)
            self.add(key, RuleTested(level=int(level), value=MATH[declared.shown](value) if declared.shown else value))

        self.each(rule, declared.args, True, add)
