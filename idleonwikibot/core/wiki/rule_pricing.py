"""A rule written as a calculator formula in its environment (:mod:`core.logic.rule_environment`).

Every term the rule reads is worked out from the build, the fresh-account profile and the rules it
calls, as the runner reads it; the page's input the fact declares (``L``, ``gambitPoints``) is
written by its name. A rule the formula calls with the input is written out as its own text
(``Log2(points)`` is ``log(max(points, 1)) / 0.6931471805599453``), so the gadget needs no function
of the game's. Nothing is bound by the caller.
"""

from __future__ import annotations

from collections.abc import Sequence

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.logic.rule_environment import Environment, EnvironmentRunner
from idleonwikibot.core.logic.run_rule import (
    BLOCK,
    RuleRefused,
    parsed_expression,
    parsed_statements,
)
from idleonwikibot.core.wiki.rule_formula import RuleCost, RuleWriter
from idleonwikibot.facts.rules import GameRule


class PricedWriter(RuleWriter):
    """One row's rule, written with the page's input as ``variable``."""

    def __init__(self, rule: GameRule, arguments: Sequence[object], environment: Environment, variable: str = "L") -> None:
        if variable not in rule.page_inputs:
            raise RuleRefused(f"{rule.name} declares no page input {variable!r}")
        super().__init__(rule, arguments, as_code(rule.page_inputs[variable]), {})
        self.environment = environment.with_calls(rule.calls)
        self.runner = EnvironmentRunner(dict(zip(rule.inputs, arguments, strict=False)), self.environment)
        #: The game's scratch maps, shared with the rules this one calls.
        self.scratch: dict[str, object] = self.runner.scratch
        self.variable = variable

    def call(self, node: Node) -> str:
        callee = self._field(node, "function")
        method = nodes.own_text(callee.child_by_field_name("property") or callee) if callee.type == "member_expression" else ""
        if not method.startswith(BLOCK):
            return super().call(node)
        arguments = self._field(node, "arguments").named_children
        key = nodes.own_text(arguments[0])[1:-1] if arguments and arguments[0].type == "string" else None
        name = method[len(BLOCK):] if key is None else f"{method[len(BLOCK):]}.{key}"
        branch = self.rule.calls.get(name)
        if branch is None:
            raise self.refuse(node, "a call on the page's input to a rule the fact does not store")
        passed = arguments if key is None else arguments[1:]
        return f"({self._inner(name, branch.inputs, branch.statements, branch.expression, passed)})"

    def _inner(self, name: str, inputs: Sequence[str], statements: Sequence[str], expression: str, passed: Sequence[Node]) -> str:
        """A called rule written out: each argument that reads the input as its text, the rest worked out."""
        inner = PricedWriter.__new__(PricedWriter)
        inner.rule = GameRule(name=name, inputs=tuple(inputs), statements=tuple(statements), expression=expression, calls=self.rule.calls)
        scope = {one: self.runner.evaluate(argument) for one, argument in zip(inputs, passed, strict=False) if not self.depends(argument)}
        inner.runner = EnvironmentRunner(scope, self.environment, self.scratch)
        inner.scratch = self.scratch
        inner.environment, inner.variable, inner.level = self.environment, self.variable, self.level
        inner.symbols = {one: self.write(argument) for one, argument in zip(inputs, passed, strict=False) if self.depends(argument)}
        inner.aliases, inner.steps, inner._indices = {}, {}, {}
        if statements:
            _tree, block = parsed_statements(tuple(statements))
            for statement in block.named_children:
                inner.statement(statement)
        _tree, node = parsed_expression(expression)
        return inner.head(node)

    def _field(self, node: Node, name: str) -> Node:
        found = node.child_by_field_name(name)
        if found is None:
            raise self.refuse(node, f"no {name}")
        return found


def as_code(term: str) -> str:
    """A term name as code that names it again: a block call ``Holes("GambitPts",777,0)`` gains the
    block prefix the runner's names drop; any other term is its own code."""
    head = term.split("(", 1)[0]
    return f"m.{BLOCK}{term}" if "(" in term and head.isidentifier() else term


def priced(rule: GameRule, arguments: Sequence[object], environment: Environment, variable: str = "L") -> RuleCost:
    """``rule``'s formula for one row in ``environment``, its page input ``variable`` written by name.

    Raises:
        RuleRefused: A term no kind answers, or a part the gadget cannot write.
    """
    try:
        return PricedWriter(rule, arguments, environment, variable).cost()
    except (ExtractionError, KeyError, IndexError, TypeError, ZeroDivisionError, ValueError) as error:
        if isinstance(error, RuleRefused):
            raise
        raise RuleRefused(f"{rule.name}: {type(error).__name__}: {error}") from error
