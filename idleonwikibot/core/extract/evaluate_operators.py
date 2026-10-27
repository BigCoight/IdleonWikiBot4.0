"""Evaluating the data subset's operators: unary, binary, ternary, assignment and comma expressions, with JavaScript's truthiness and string coercion."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.errors import UnsupportedConstruct
from idleonwikibot.core.extract.evaluate_values import _js_str, js_truthy


class _Operators:
    """Evaluates operator expressions."""

    if TYPE_CHECKING:

        def evaluate(self, node: Node) -> Any: ...

        def _unsupported(self, node: Node) -> UnsupportedConstruct: ...

        def _field(self, node: Node, name: str) -> Node: ...

        def _assign(self, target: Node, value: Any) -> None: ...


    def _eval_assignment_expression(self, node: Node) -> Any:
        """Assignment used as an expression, yielding the assigned value.

        Older bundles rebind and use a variable in one breath::

            ((t = new l()).h.lvReqToEquip = 0)

        so the assignment's target object is itself an assignment.
        """
        value = self.evaluate(self._field(node, "right"))
        self._assign(self._field(node, "left"), value)
        return value

    def _eval_sequence_expression(self, node: Node) -> Any:
        # `(a, b, c)` evaluates every operand and yields the last.
        value: Any = None
        for child in node.named_children:
            value = self.evaluate(child)
        return value

    def _eval_unary_expression(self, node: Node) -> Any:
        operator = nodes.own_text(self._field(node, "operator"))
        operand = self.evaluate(self._field(node, "argument"))
        if operator == "-":
            return -operand
        if operator == "+":
            return operand
        # `!0` and `!1` are how the Closure compiler writes true and false.
        if operator == "!":
            return not js_truthy(operand)
        if operator == "~":
            return ~int(operand)
        raise self._unsupported(node)

    def _eval_binary_expression(self, node: Node) -> Any:
        operator = nodes.own_text(self._field(node, "operator"))
        left = self.evaluate(self._field(node, "left"))
        right = self.evaluate(self._field(node, "right"))
        if operator == "+":
            if isinstance(left, str) or isinstance(right, str):
                return f"{_js_str(left)}{_js_str(right)}"
            return left + right
        if operator == "-":
            return left - right
        if operator == "*":
            return left * right
        if operator == "/":
            return left / right if right else float("inf")
        if operator == "%":
            return left % right if right else float("nan")
        if operator in {"==", "==="}:
            return left == right
        if operator in {"!=", "!=="}:
            return left != right
        if operator == "<":
            return left < right
        if operator == ">":
            return left > right
        if operator == "<=":
            return left <= right
        if operator == ">=":
            return left >= right
        if operator == "&&":
            return right if js_truthy(left) else left
        if operator == "||":
            return left if js_truthy(left) else right
        if operator == "|":
            return int(left) | int(right)
        raise self._unsupported(node)

    def _eval_ternary_expression(self, node: Node) -> Any:
        condition = self.evaluate(self._field(node, "condition"))
        branch = "consequence" if js_truthy(condition) else "alternative"
        return self.evaluate(self._field(node, branch))
