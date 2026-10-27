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
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.models._core.base import Model

__all__ = ["GameRule", "RuleBranch", "RuleRefused", "Rules"]


class RuleBranch(Model):
    """One branch's return expression, as the bundle writes it."""

    #: The function's parameters after the dispatch key, in order.
    inputs: list[str]
    #: What runs before the return, the minifier's folded prelude first.
    statements: list[str]
    expression: str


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

    def run(
        self,
        *arguments: Any,
        bindings: Mapping[str, Any] | None = None,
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
