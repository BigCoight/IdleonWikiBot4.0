"""How a cost rule's values and effects are written as a gadget formula: arithmetic, Math calls, a test on the level, and the locals a rule assigns."""

from __future__ import annotations

import contextlib
from typing import TYPE_CHECKING

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.evaluate_values import js_truthy
from idleonwikibot.core.logic.run_rule import RuleRefused, RuleRunner
from idleonwikibot.core.logic.term_names import term_name
from idleonwikibot.core.wiki.cost_formula import number
from idleonwikibot.facts._core.rules import GameRule

#: ``Math`` functions and the gadget function each is written as.
_MATH = {"pow": "pow", "floor": "floor", "ceil": "ceil", "max": "max", "min": "min", "round": "jsround", "log": "log"}

#: Engine calls that pass their one argument through.
_PASSING = {"asNumber", "__cast"}

#: The arithmetic the gadget writes as the rule does.
_ARITHMETIC = {"+", "-", "*", "/", "%"}

#: A test on the level, as ``(swap sides, swap branches)`` of ``ifless(a, b, ...)``.
_LESS = {"<": (False, False), ">": (True, False), ">=": (False, True), "<=": (True, True)}


class _Terms:
    """Writes a rule's values and effects as formula text."""

    rule: GameRule
    runner: RuleRunner
    symbols: dict[str, str]
    aliases: dict[str, str]
    level: str
    #: What the level term, the page's input, is written as.
    variable = "L"

    if TYPE_CHECKING:

        def refuse(self, node: Node, why: str) -> RuleRefused: ...

        def name(self, node: Node) -> str | None: ...

        def depends(self, node: Node) -> bool: ...

        def condition(self, node: Node) -> bool | tuple[str, Node, Node]: ...


    def value(self, node: Node) -> float:
        found = self.runner.evaluate(node)
        if isinstance(found, bool) or not isinstance(found, int | float):
            raise self.refuse(node, f"worked out to {found!r}, not a number")
        return float(found)

    def truthy(self, node: Node) -> bool:
        return bool(js_truthy(self.runner.evaluate(node)))

    def write(self, node: Node) -> str:
        """``node`` as gadget text: worked out where it does not read the level."""
        if not self.depends(node):
            return number(self.value(node))
        found = self.name(node)
        if found == self.level:
            return self.variable
        if found is not None and found in self.symbols:
            return f"({self.symbols[found]})"
        kind = node.type
        if kind == "parenthesized_expression":
            return self.write(node.named_children[0])
        if kind == "binary_expression":
            operator = nodes.own_text(node.child_by_field_name("operator") or node)
            if operator not in _ARITHMETIC:
                raise self.refuse(node, f"a level test `{operator}` outside a branch")
            left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
            assert left is not None and right is not None
            return f"({self.write(left)} {operator} {self.write(right)})"
        if kind == "unary_expression":
            operator = nodes.own_text(node.child_by_field_name("operator") or node)
            argument = node.child_by_field_name("argument")
            assert argument is not None
            if operator == "-":
                return f"(0 - {self.write(argument)})"
            if operator == "+":
                return self.write(argument)
        if kind == "call_expression":
            return self.call(node)
        if kind == "ternary_expression":
            return self.branch(node)
        if kind == "sequence_expression":
            *effects, last = node.named_children
            for one in effects:
                self.effect(one)
            return self.write(last)
        raise self.refuse(node, f"a {kind} the gadget cannot write")

    def call(self, node: Node) -> str:
        callee, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
        if callee is None or arguments is None or callee.type != "member_expression":
            raise self.refuse(node, "a call the gadget cannot write")
        method = nodes.own_text(callee.child_by_field_name("property") or callee)
        receiver = nodes.own_text(callee.child_by_field_name("object") or callee)
        args = arguments.named_children
        if method in _PASSING and args:
            return self.write(args[0])
        if receiver == "Math" and method in _MATH:
            return f"{_MATH[method]}({', '.join(self.write(one) for one in args)})"
        raise self.refuse(node, "a call on the level the gadget has no function for")

    def branch(self, node: Node) -> str:
        condition = node.child_by_field_name("condition")
        then, other = node.child_by_field_name("consequence"), node.child_by_field_name("alternative")
        assert condition is not None and then is not None and other is not None
        test = self.condition(condition)
        if isinstance(test, bool):
            return self.write(then if test else other)
        operator, left, right = test
        a, b, yes, no = self.write(left), self.write(right), self.write(then), self.write(other)
        if operator in {"==", "==="}:
            return f"ifequal({a}, {b}, {yes}, {no})"
        if operator in {"!=", "!=="}:
            return f"ifequal({a}, {b}, {no}, {yes})"
        if operator in _LESS:
            sides, branches = _LESS[operator]
            a, b = (b, a) if sides else (a, b)
            yes, no = (no, yes) if branches else (yes, no)
            return f"ifless({a}, {b}, {yes}, {no})"
        raise self.refuse(node, f"a level test `{operator}` the gadget cannot write")

    def effect(self, node: Node) -> None:
        """An expression run for what it assigns."""
        node = nodes.unwrapped(node)
        if node.type == "sequence_expression":
            for one in node.named_children:
                self.effect(one)
            return
        if node.type == "assignment_expression":
            left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
            assert left is not None and right is not None
            self.assign(left, right)
            return
        if node.type == "ternary_expression":
            condition = node.child_by_field_name("condition")
            then, other = node.child_by_field_name("consequence"), node.child_by_field_name("alternative")
            assert condition is not None and then is not None and other is not None
            if self.depends(condition):
                raise self.refuse(node, "a step guarded by the level")
            self.effect(then if self.truthy(condition) else other)
            return
        if node.type == "binary_expression":
            operator = nodes.own_text(node.child_by_field_name("operator") or node)
            left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
            if operator in {"&&", "||"} and left is not None and right is not None:
                if self.depends(left):
                    raise self.refuse(node, "a step guarded by the level")
                if self.truthy(left) == (operator == "&&"):
                    self.effect(right)
                return
        if not self.depends(node):
            self.runner.evaluate(node)
            return
        raise self.refuse(node, "an effect the gadget cannot write")

    def assign(self, target: Node, value: Node) -> None:
        """``target = value``: run where it reads no level, else kept as formula text."""
        local = nodes.own_text(target) if target.type == "identifier" else None
        named = self.name(value)
        if local is not None and named is not None and named.isidentifier() \
                and nodes.unwrapped(value).type == "call_expression" and named not in self.runner.bindings:
            # `e = getGameAttribute("DNSM")`: the local stands for the attribute, and holds it where the runner reads one.
            self.aliases[local] = named
            with contextlib.suppress(RuleRefused):
                self.runner.bindings[local] = self.runner.evaluate(value)
            return
        if local is None:
            # A scratch value on a game map (`DNSM.h.Cost = ...`): kept as text, read back by name.
            key = self.name(target)
            if key is None:
                raise self.refuse(target, "an assignment to something unnamed")
            if self.depends(value):
                self.symbols[key] = self.write(value)
            else:
                self.symbols.pop(key, None)
                # Held as the game holds it (a number, or a table's text the rule splits), read back by name.
                held = self.runner.evaluate(value)
                self.runner.bindings[key] = held
                plain = term_name(target)
                if plain is not None:
                    self.runner.bindings[plain] = held
            return
        if self.depends(value) or local in self.symbols:
            self.symbols[local] = self.write(value)
            return
        self.runner.bindings[local] = self.runner.evaluate(value)
