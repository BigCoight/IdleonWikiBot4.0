"""How a roll's reader reads one value: a number, a random call, a draw, an attribute read."""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped
from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.rolls.common import (
    DRAW,
    RANDOM_BETWEEN,
    RANDOM_FLOAT,
    RANDOM_INT,
    Path,
    _Pending,
    _rounded,
)


def _math(node: Node, name: str, source: bytes) -> list[Node] | None:
    """The arguments of ``Math.<name>(...)``, or None where ``node`` is no such call."""
    node = unwrapped(node)
    callee = node.child_by_field_name("function") if node.type == "call_expression" else None
    held = callee.child_by_field_name("object") if callee is not None and callee.type == "member_expression" else None
    called = callee.child_by_field_name("property") if callee is not None else None
    arguments = node.child_by_field_name("arguments")
    if held is None or called is None or arguments is None:
        return None
    if text_of(held, source) != "Math" or text_of(called, source) != name:
        return None
    return list(arguments.named_children)


def _product(node: Node, source: bytes) -> tuple[Node, Node] | None:
    """The two sides of ``a*b``, or None where ``node`` is no product."""
    node = unwrapped(node)
    operator = node.child_by_field_name("operator")
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if node.type != "binary_expression" or operator is None or text_of(operator, source) != "*" or left is None or right is None:
        return None
    return unwrapped(left), unwrapped(right)


def _uniform(node: Node, source: bytes) -> bool:
    """Whether ``node`` is ``c.randomFloat()``, a uniform draw in [0, 1)."""
    node = unwrapped(node)
    callee = node.child_by_field_name("function") if node.type == "call_expression" else None
    called = callee.child_by_field_name("property") if callee is not None and callee.type == "member_expression" else None
    arguments = node.child_by_field_name("arguments")
    return called is not None and text_of(called, source) == RANDOM_FLOAT and arguments is not None and not arguments.named_children


def stepped_draw(node: Node, source: bytes) -> dict[str, float] | None:
    """``base*Math.pow(ratio,Math.floor(scale*Math.pow(c.randomFloat(),power)))``: an amount stepped by a power
    of a uniform draw, as its four numbers; None for any other shape."""
    outer = _product(node, source)
    powered = _math(outer[1], "pow", source) if outer is not None else None
    floored = _math(powered[1], "floor", source) if powered is not None and len(powered) == 2 else None
    inner = _product(floored[0], source) if floored is not None and len(floored) == 1 else None
    drawing = _math(inner[1], "pow", source) if inner is not None else None
    if outer is None or powered is None or inner is None or drawing is None or len(drawing) != 2 or not _uniform(drawing[0], source):
        return None
    numbers = [unwrapped(one) for one in (outer[0], powered[0], inner[0], drawing[1])]
    if any(one.type != "number" for one in numbers):
        return None
    base, ratio, scale, power = (float(literal(one, source)) for one in numbers)
    return {"base": base, "ratio": ratio, "scale": scale, "power": power}


class _Values:
    """Reads the values a branch's statements hold."""

    source: bytes
    known: dict[str, str]
    uses: bool
    _affecting: dict[tuple[int, int, bool], bool]

    def _value(self, node: Node, path: Path) -> Any:
        """An item or a quantity as the code writes it."""
        node = unwrapped(node)
        if node.type == "identifier" and text_of(node, self.source) in path.env:
            return self._value(path.env[text_of(node, self.source)], path)
        if node.type in ("string", "number"):
            return literal(node, self.source)
        if node.type == "string" or node.type == "template_string":
            return {"computed": text_of(node, self.source)}
        random = self._random_call(node)
        if random is not None:
            kind, low, high = random
            return {"random": kind, "low": low, "high": high}
        if node.type == "binary_expression" and self._operator(node) == "+":
            left, right = unwrapped(self._field(node, "left")), unwrapped(self._field(node, "right"))
            member = self._random_call(_rounded(right))
            if left.type == "string" and member is not None and member[0] == RANDOM_INT:
                return {"family": literal(left, self.source), "low": member[1], "high": member[2]}
        stepped = stepped_draw(node, self.source)
        if stepped is not None:
            return {"computed": text_of(node, self.source), "stepped": stepped}
        return {"computed": text_of(node, self.source)}

    def _random_call(self, node: Node) -> tuple[str, float, float] | None:
        """``c.randomInt(a,b)``, ``c.randomFloatBetween(a,b)`` or ``c.randomFloat()``."""
        node = unwrapped(node)
        if node.type != "call_expression":
            return None
        callee = self._field(node, "function")
        if callee.type != "member_expression":
            return None
        name = text_of(self._field(callee, "property"), self.source)
        arguments = self._field(node, "arguments").named_children
        if name == RANDOM_FLOAT and not arguments:
            return (RANDOM_FLOAT, 0.0, 1.0)
        if name in (RANDOM_INT, RANDOM_BETWEEN) and len(arguments) == 2:
            try:
                low, high = (literal(one, self.source) for one in arguments)
            except FactNotFound:
                return None
            if isinstance(low, str) or isinstance(high, str):
                return None
            return (name, float(low), float(high))
        return None

    def _is_draw(self, value: Any) -> bool:
        return isinstance(value, dict) and value.get("random") in (RANDOM_INT, RANDOM_BETWEEN)

    def _next_tests_draw(self, rest: list[Node]) -> bool:
        """Whether the next step is a test that reads the draw.

        A second roll may come between the draw and its thresholds
        (``71<c.randomInt(1,100) ? 45>DummyNumber ? … : … : 25>DummyNumber ? …``);
        the tests on both of its arms are then the next ones.
        """
        for step in rest:
            step = unwrapped(step)
            while step.type in ("expression_statement", "sequence_expression") and step.named_children:
                step = unwrapped(step.named_children[0])
            if step.type in ("ternary_expression", "if_statement"):
                condition = self._field(step, "condition")
                if self._reads_draw_anywhere(condition):
                    return True
                if not self._draws_anywhere(condition):
                    return False
                arms = [step.child_by_field_name(name) for name in ("consequence", "alternative")]
                return any(
                    self._next_tests_draw([arm.named_children[0] if arm.type == "else_clause" else arm])
                    for arm in arms
                    if arm is not None and (arm.type != "else_clause" or arm.named_children)
                )
            if step.type == _Pending.type:
                return self._reads_draw_anywhere(step.test)  # type: ignore[attr-defined]
            return False
        return False

    def _draws_anywhere(self, node: Node) -> bool:
        """Whether ``node`` makes a random call of its own."""
        node = unwrapped(node)
        if self._random_call(node) is not None:
            return True
        return any(self._draws_anywhere(child) for child in node.named_children)

    def _reads_draw(self, node: Node) -> bool:
        """Whether ``node`` is a read of the draw, ``getGameAttribute("DummyNumber")``."""
        return self._reads_attribute(node, DRAW)

    def _reads_attribute(self, node: Node, name: str) -> bool:
        """Whether ``node`` is ``getGameAttribute(name)``."""
        node = unwrapped(node)
        if node.type != "call_expression":
            return False
        arguments = self._field(node, "arguments").named_children
        callee = self._field(node, "function")
        method = callee.child_by_field_name("property")
        return (
            method is not None
            and text_of(method, self.source) == "getGameAttribute"
            and len(arguments) == 1
            and arguments[0].type == "string"
            and literal(arguments[0], self.source) == name
        )

    def _reads_draw_anywhere(self, node: Node) -> bool:
        node = unwrapped(node)
        if self._reads_draw(node):
            return True
        return any(self._reads_draw_anywhere(child) for child in node.named_children)

    def _field(self, node: Node, name: str) -> Node:
        child = node.child_by_field_name(name)
        if child is None:
            raise FactNotFound(f"a {node.type} with no {name}")
        return child

    def _operator(self, node: Node) -> str:
        operator = node.child_by_field_name("operator")
        return text_of(operator, self.source) if operator is not None else ""
