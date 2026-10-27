"""The rules shape: a fact whose record is game rules, each read where it is written.

A rule is ``{"inputs", "statements", "expression"}``, as the subjects run it
(:class:`~facts.rules.RuleBranch`). It is written in one of three places:

- a branch of a dispatch function (:class:`BranchRule`), as
  :func:`~core.extract.rule_expressions.branch_rule` reads it;
- a whole function returning one value (:class:`FunctionRule`);
- one expression inside other code, named by what it reads
  (:class:`ExpressionRule`, :func:`sub_expression`).

:class:`RuleSet` declares a fact's rules by name: ``{"block", "rules"}``. A rule
that is not found refuses the whole fact.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    Run,
    find_written,
    function_body,
    text_of,
)
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.rule_expressions import branch_rule
from idleonwikibot.facts.shapes.anchors import Screen, one_screen


def function_rule(body: Node, source: bytes) -> dict[str, object]:
    """``{"inputs", "statements", "expression"}`` for a function that returns one value.

    Raises:
        FactNotFound: If the function's last statement is not a ``return`` of a value.
    """
    function = body.parent
    parameters = function.child_by_field_name("parameters") if function else None
    parts = body.named_children
    last = parts[-1] if parts else None
    if parameters is None or last is None or last.type != "return_statement" or not last.named_children:
        raise FactNotFound("the function does not end in a return of a value")
    return {
        "inputs": [text_of(one, source) for one in parameters.named_children],
        "statements": [text_of(one, source) for one in parts[:-1]],
        "expression": text_of(last.named_children[0], source),
    }


def sub_expression(
    root: Node, source: bytes, what: str, *runs: Run, kind: str = "call_expression", anchored: bool = True
) -> str:
    """The one ``kind`` of expression under ``root`` written with ``runs`` of
    leaves (see :func:`core.extract.code_literals.written`), the first starting
    it unless not ``anchored`` -- the runs name the term by what it reads.
    Nested matches keep the innermost: the term, not the formula around it.

    Raises:
        FactNotFound: If no expression matches, or two different ones do.
    """
    found = {text_of(one, source) for one in find_written(root, source, (kind,), *runs, anchored=anchored)}
    innermost = {one for one in found if not any(other != one and other in one for other in found)}
    if len(innermost) != 1:
        raise FactNotFound(f"{what}: {len(innermost)} expressions match, not one")
    return innermost.pop()


def _parameters(body: Node, source: bytes) -> list[str]:
    """The parameters of the function whose body is ``body``.

    Raises:
        FactNotFound: If ``body`` is not a function's body.
    """
    parameters = body.parent.child_by_field_name("parameters") if body.parent is not None else None
    if parameters is None:
        raise FactNotFound("the rule's block is not a function")
    return [text_of(one, source) for one in parameters.named_children]


@dataclass(frozen=True, slots=True)
class BranchRule:
    """The branch ``key`` of ``_customBlock_<block>``."""

    block: str
    key: str

    def read(self, root: Node, source: bytes) -> dict[str, Any]:
        return branch_rule(function_body(root, source, self.block), source, self.key)


@dataclass(frozen=True, slots=True)
class FunctionRule:
    """The whole function ``_customBlock_<block>``, returning one value."""

    block: str

    def read(self, root: Node, source: bytes) -> dict[str, Any]:
        return function_rule(function_body(root, source, self.block), source)


@dataclass(frozen=True, slots=True)
class ExpressionRule:
    """One expression written with ``runs`` (:func:`sub_expression`), searched
    in the behaviour ``within`` names, or the node the fact is pointed at. Its
    inputs are none, or with ``parameters`` the parameters of the function the
    fact is pointed at (a ``Block``)."""

    what: str
    runs: tuple[Run, ...]
    kind: str = "call_expression"
    within: Screen | None = None
    parameters: bool = False

    def read(self, root: Node, source: bytes) -> dict[str, Any]:
        scope = one_screen(root, source, self.within) if self.within is not None else root
        expression = sub_expression(scope, source, self.what, *self.runs, kind=self.kind)
        return {"inputs": _parameters(root, source) if self.parameters else [], "statements": [], "expression": expression}


#: Where one rule is written.
type RulePart = BranchRule | FunctionRule | ExpressionRule


@dataclass(frozen=True, eq=False)
class RuleSet:
    """A fact's rules by name: ``{"block": block, "rules": {name: rule}}``.
    Compared and hashed as itself, as a reader function is."""

    rules: Mapping[str, RulePart]
    #: The dispatch function the rules belong to; empty for whole functions.
    block: str = ""

    def __call__(self, node: Node, source: bytes) -> Record:
        read: dict[str, Any] = {}
        for name, part in self.rules.items():
            try:
                read[name] = part.read(node, source)
            except FactNotFound as error:
                raise FactNotFound(f"{name}: {error}") from error
        return {"block": self.block, "rules": read}
