"""How a repository runs a rule the extract stage stored from the game's code.

A rules fact (:func:`core.extract.rule_expressions.rules_fact`) holds, per
branch, the expression the game returns and the inputs it takes. A repository
that derives a table asks for the fact here and runs each rule with
:meth:`GameRule.run`; the formula is the game's text, run by
:mod:`core.logic.run_rule`, and never restated.

**A rule that cannot run is a problem recorded against the repository**, and
the repository holds no row for it: a table built from a guessed term would
look like the game's.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import code_fact

__all__ = ["GameRule", "RuleRefused", "game_rules", "least_real", "least_whole"]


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


def game_rules(repo: Repository[Any], fact: str) -> dict[str, GameRule] | None:
    """The rules of ``_customblocks.<fact>``, by branch key, or None.

    None, with the problem recorded, where the build's code could not be read;
    None quietly where the build predates the facts pass (see
    :func:`repos.code_facts.code_fact`).
    """
    found = code_fact(repo, fact)
    if found is None:
        return None
    block = found["block"]
    return {
        key: GameRule(
            name=f"{block}.{key}",
            inputs=tuple(rule["inputs"]),
            statements=tuple(rule["statements"]),
            expression=rule["expression"],
        )
        for key, rule in found["rules"].items()
    }


def least_whole(reaches: Callable[[int], bool], low: int, high: int) -> int | None:
    """The least whole number in ``[low, high]`` that ``reaches``, or None.

    ``reaches`` must be false then true as its input grows -- a count of kills
    against a threshold -- which every rule this is used on is.
    """
    if not reaches(high):
        return None
    if reaches(low):
        return low
    while low < high:
        middle = (low + high) // 2
        if reaches(middle):
            high = middle
        else:
            low = middle + 1
    return low


def least_real(
    reaches: Callable[[float], bool], low: float, high: float, places: int = 9
) -> float | None:
    """The least number in ``[low, high]`` that ``reaches``, to ``places`` decimals, or None.

    As :func:`least_whole`, over a continuous input.
    """
    if not reaches(high):
        return None
    if reaches(low):
        return low
    step = 10.0**-places
    while high - low > step:
        middle = (low + high) / 2
        if reaches(middle):
            high = middle
        else:
            low = middle
    return round(high, places)
