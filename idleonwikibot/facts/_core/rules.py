"""The record a rules fact holds, and the runnable rule a repository asks for.

A rules fact (:func:`core.extract.rule_expressions.rules_fact`) holds, per
branch of a dispatch function, the expression the game returns and the inputs
it takes. A repository that derives a table asks for one branch with
:meth:`repos.base.Repository.rule` and runs it with :meth:`GameRule.run`; the
formula is the game's text, run by :mod:`core.logic.run_rule`, and never
restated.

**A rule that cannot run is a problem recorded against the repository**, and
the repository holds no row for it: a table built from a guessed term would
look like the game's.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

from idleonwikibot.core.logic.page_inputs import as_read, own_terms
from idleonwikibot.core.logic.rule_choices import named_calls
from idleonwikibot.core.logic.rule_environment import Environment, GameValue, run_branch
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.models._core.base import Model

__all__ = ["GameRule", "RuleBranch", "RuleCalls", "RuleReads", "RuleRefused", "Rules", "SaveSlot", "SectionPick"]


class SectionPick(Model):
    """A row of a section an argument picks: the section, and the indices before it (a number, or
    another argument picking an outer row)."""

    section: str
    path: list[int | str] = []


class SaveSlot(Model):
    """A save slot a rule reads by number: the attribute and the numbers, outermost first."""

    attribute: str
    path: list[int]


class RuleReads(Model):
    """What one branch reads, by kind (:mod:`core.extract.rule_reads`), each sorted."""

    arguments: list[str] = []
    #: Sections of the build, read as ``CustomLists.h.<section>``.
    data: list[str] = []
    #: Other game attributes: the save, the game's scratch map, a count it keeps.
    attributes: list[str] = []
    #: The engine's own state: the scene, a server variable, a random draw.
    engine: list[str] = []
    #: Other rules, ``<Block>.<key>`` or a whole function's name.
    calls: list[str] = []
    #: Anything else: refused by the runner where it reaches one.
    unknown: list[str] = []
    #: Each argument that picks a row of a section, by the argument.
    indexes: dict[str, SectionPick] = {}
    #: The save slots read by number.
    slots: list[SaveSlot] = []


class RuleBranch(Model):
    """One branch's return expression, as the bundle writes it."""

    #: The function's parameters after the dispatch key, in order.
    inputs: list[str]
    #: What runs before the return, the minifier's folded prelude first.
    statements: list[str]
    expression: str
    reads: RuleReads = RuleReads()
    #: The terms a page sets rather than the game, by the page's name for each (``L``).
    page_inputs: dict[str, str] = {}


class RuleCalls(Model):
    """Every branch the rules facts call, once per build (``facts/plumbing/rules/rule_calls.py``)."""

    #: The branches, by the name each call uses (``Holes2.Cglunko_upgBon``, ``Log2``).
    calls: dict[str, RuleBranch] = {}
    #: Calls no branch answers: a key worked out at run time, a function that returns nothing.
    unanswered: list[str] = []


class Rules(Model):
    """The branches of one dispatch function, by key.

    A fact holding more than its rules -- a cap, a list of labels -- subclasses
    this and adds them.
    """

    #: The function, without the ``_customBlock_`` prefix; empty where the
    #: rules are whole functions rather than branches of one.
    block: str
    rules: dict[str, RuleBranch]

    def rule(self, key: str) -> GameRule:
        """The branch ``key``, ready to run.

        Raises:
            KeyError: If the fact holds no such branch: a repository asking for
                one its fact does not read is a mistake in the repository.
        """
        branch = self.rules[key]
        return GameRule(
            name=f"{self.block}.{key}",
            inputs=tuple(branch.inputs),
            statements=tuple(branch.statements),
            expression=branch.expression,
            reads=branch.reads,
            page_inputs=dict(branch.page_inputs),
        )

    def all(self) -> dict[str, GameRule]:
        """Every branch, ready to run, by key."""
        return {key: self.rule(key) for key in self.rules}


@dataclass(frozen=True, slots=True)
class GameRule:
    """One branch's return expression, with the inputs it takes."""

    #: ``<block>.<key>``, for messages.
    name: str
    inputs: tuple[str, ...]
    #: What runs before the return, as the bundle writes it. Kept for the patch
    #: report; a repository binds the terms these compute.
    statements: tuple[str, ...]
    expression: str
    reads: RuleReads = field(default_factory=RuleReads)
    #: The terms a page sets, by the page's name for each.
    page_inputs: Mapping[str, str] = field(default_factory=dict)

    def at(self, environment: Environment, *arguments: GameValue, **page: GameValue) -> float:
        """The rule's value for these arguments in ``environment``, with the page's inputs by name.

        Every term comes from the environment (the build, the fresh-account profile, the rules
        this one calls); a page passes only the inputs the fact declares (``L=3``).

        Raises:
            RuleRefused: If a page input is not declared, the rule reads a term no kind answers,
                or returns something that is not a number or a test.
        """
        undeclared = sorted(set(page) - set(self.page_inputs))
        if undeclared:
            raise RuleRefused(f"{self.name} declares no page input {', '.join(undeclared)}")
        terms = {self.page_inputs[name]: value for name, value in page.items()}
        value = run_branch(self, arguments, environment, inputs=terms)
        if isinstance(value, bool) or not isinstance(value, int | float):
            raise RuleRefused(f"{self.name} returned {value!r}, not a number")
        return float(value)

    def run(
        self,
        *arguments: GameValue,
        bindings: Mapping[str, GameValue] | None = None,
        with_statements: bool = False,
    ) -> float:
        """The rule's value for these inputs and terms.

        Args:
            with_statements: Run the stored statements before the expression,
                where the expression reads a local they declare. Otherwise the
                caller binds what they compute.

        Raises:
            RuleRefused: If the rule reads anything not given, or returns
                something that is not a number.
        """
        value = run_rule(
            self.expression,
            self.inputs,
            arguments,
            bindings,
            self.statements if with_statements else (),
        )
        if isinstance(value, bool) or not isinstance(value, int | float):
            raise RuleRefused(f"{self.name} returned {value!r}, not a number")
        return float(value)

    def term_as_read(self, term: str) -> str:
        """``term``, declared in some build's names for the rule's inputs, as this rule reads it
        (:func:`core.logic.page_inputs.as_read` over its inputs)."""
        return as_read(term, own_terms(self.expression, self.statements, self.inputs), self.inputs)

    def text(self, environment: Environment | None = None, *arguments: GameValue) -> str:
        """The text the rule returns for these arguments, run in ``environment`` where one is given;
        without one the rule may read nothing but its arguments (a branch that returns a literal).

        Raises:
            RuleRefused: If the rule reads a term no kind answers, or returns something that is not a text.
        """
        value = (run_branch(self, arguments, environment) if environment is not None
                 else run_rule(self.expression, self.inputs, arguments, None, ()))
        if not isinstance(value, str):
            raise RuleRefused(f"{self.name} returned {value!r}, not a text")
        return value

    def holds(self, environment: Environment, terms: Mapping[str, GameValue]) -> bool:
        """Whether the rule answers yes (true, or any number but 0) in ``environment``, with ``terms``
        bound by their names (an input, or a term such as ``this._SkillIconSelected``).

        Raises:
            RuleRefused: If the rule reads a term no kind answers, or returns something that is not a number or a test.
        """
        value = self._answer(environment, terms)
        return value if isinstance(value, bool) else value != 0

    def number(self, environment: Environment, terms: Mapping[str, GameValue]) -> float:
        """The rule's number in ``environment``, with ``terms`` bound by their names, as :meth:`holds` binds them.

        Raises:
            RuleRefused: If the rule reads a term no kind answers, or returns something that is not a number.
        """
        value = self._answer(environment, terms)
        if isinstance(value, bool):
            raise RuleRefused(f"{self.name} returned {value!r}, not a number")
        return float(value)

    def _answer(self, environment: Environment, terms: Mapping[str, GameValue]) -> bool | int | float:
        value = run_branch(self, (), environment, inputs=terms)
        if isinstance(value, bool):
            return value
        if not isinstance(value, int | float):
            raise RuleRefused(f"{self.name} returned {value!r}, not a number or a test")
        return value

    def pick(self, method: str, terms: Mapping[str, GameValue]) -> str:
        """The name the rule picks, where its arms are calls of ``method`` naming a choice
        (``setAnimation("green")``, :func:`core.logic.rule_choices.named_calls`), with ``terms``
        bound by their names.

        Raises:
            RuleRefused: If the rule reads anything not given, or picks no name.
        """
        value = run_rule(self.expression, self.inputs, (), {**named_calls(self.expression, method), **terms})
        if not isinstance(value, str):
            raise RuleRefused(f"{self.name} returned {value!r}, not a name")
        return value
