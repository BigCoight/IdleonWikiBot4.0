"""The repository kinds of a :class:`Rule` run over levels: ``Mode.SUMMED`` up to a row's bound (a cost to max),
``Mode.AT`` a level each row holds, and ``Mode.TESTED`` each level the rule's code tests on its own.

The kind's ``build`` is written once, here. The rule runs in the build's environment with only the page's inputs passed.
"""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.core.logic.rule_math import MATH
from idleonwikibot.core.logic.run_rule import RuleRefused, exact_levels
from idleonwikibot.models._core.rule_price import RuleTested, RuleTotal
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared import Declared
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos._core.rule_runs import environment


class SummedRepo(Declared[RuleTotal]):
    """A rule summed over its page input on each row of another repository (a :class:`Rule`, ``Mode.SUMMED``)."""

    mode = Mode.SUMMED

    def build(self) -> None:
        declared = self.declared
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        built, rows = environment(self), dict(self.over.items())

        def add(key: str, arguments: list[float | str]) -> None:
            upto = Declared.fields(rows[key], (str(declared.field),))[0]
            if not isinstance(upto, int | float):
                raise RuleRefused(f"the row's {declared.field} is {upto!r}, not a number")
            total = sum(rule.at(built, *arguments, **{declared.page_input: level}, **declared.page) for level in range(int(upto)))
            self.add(key, RuleTotal(total=total))

        self.each(rule, declared.args, True, add)


class TestedRepo(Repository[RuleTested]):
    """A rule at each value its code tests its page input equal to (a :class:`Rule`, ``Mode.TESTED``)."""

    declared: ClassVar[Rule]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        if cls.declared.mode is not Mode.TESTED:
            raise TypeError(f"{cls.__name__} declares a {cls.declared.mode.name.lower()} rule on a tested kind")

    def build(self) -> None:
        declared = self.declared
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        try:
            term = rule.page_inputs.get(declared.page_input)
            if term is None:
                raise RuleRefused(f"{rule.name} declares no page input {declared.page_input!r}")
            built = environment(self)
            for level in sorted(exact_levels(rule.expression, term)):
                value = rule.at(built, *declared.arguments, **{declared.page_input: level}, **declared.page)
                self.add(str(level + declared.offset), RuleTested(level=level + declared.offset, value=value))
        except RuleRefused as error:
            self.refused(rule.name, error)


class AtRepo(Declared[RuleTested]):
    """A rule on each row of another repository at a level the row holds (a :class:`Rule`, ``Mode.AT``)."""

    mode = Mode.AT

    def build(self) -> None:
        declared = self.declared
        rule = self.rule(declared.fact, declared.rule)
        if rule is None or self.lacks_input(rule):
            return
        built, rows = environment(self), dict(self.over.items())

        def add(key: str, arguments: list[float | str]) -> None:
            level = 0 if declared.field is None else Declared.fields(rows[key], (declared.field,))[0]
            if not isinstance(level, int | float):
                raise RuleRefused(f"the row's {declared.field} is {level!r}, not a number")
            page = {**self.page_of(rows[key]), **({} if declared.field is None else {declared.page_input: level})}
            value = rule.at(built, *arguments, *declared.arguments, **page)
            self.add(key, RuleTested(level=int(level), value=MATH[declared.shown](value) if declared.shown else value))

        self.each(rule, declared.args, True, add)
