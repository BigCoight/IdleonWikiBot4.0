"""Evaluate the JavaScript subset the game bundle uses for its data.

This replaces string-slicing helpers (``getFromSplitArray``,
``getFromArrayArray``, ``getFrom4dArray``, ``strToArray`` and the placeholder-swap
hacks inside them). Rather than guessing at structure with regular expressions,
this walks the tree-sitter parse tree and evaluates it.

The subset is deliberately small. Measured over 115 data functions:

===========================================  =====
``return [ ...literals... ]``                   97
``return "a b c".split(" ")``                    8
``var a = new l(); a.h["1"] = "..."``           10
===========================================  =====

Anything outside the subset raises :class:`UnsupportedConstruct` naming the node
type and byte offset, so a new construct in a future patch is a loud, locatable
failure rather than silently missing data.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract import nodes, reading
from idleonwikibot.core.extract.errors import UnknownIdentifier, UnsupportedConstruct
from idleonwikibot.core.extract.values import HaxeMap, MapReserved

# A collector is a shim standing in for an engine method such as
# `addNewMonster(name, def)`. It receives the evaluated arguments.
Collector = Callable[..., Any]

_HEX = re.compile(r"^0[xX][0-9a-fA-F_]+$")
_OCT = re.compile(r"^0[oO][0-7_]+$")
_BIN = re.compile(r"^0[bB][01_]+$")
_LEGACY_OCT = re.compile(r"^0[0-7]+$")

_SIMPLE_ESCAPES = {
    "n": "\n",
    "t": "\t",
    "r": "\r",
    "b": "\b",
    "f": "\f",
    "v": "\v",
    "0": "\0",
    "\\": "\\",
    '"': '"',
    "'": "'",
    "`": "`",
    "/": "/",
    "\n": "",  # line continuation
}


def _snippet(node: Node, limit: int = 160) -> str:
    body = " ".join(nodes.own_text(node).split())
    return body if len(body) <= limit else body[: limit - 1] + "…"


def js_truthy(value: Any) -> bool:
    """JavaScript truthiness, which differs from Python's for ``0.0`` and ``""``."""
    if value is None or value is False:
        return False
    if isinstance(value, (int, float)):
        return value != 0 and value == value  # NaN is falsy
    if isinstance(value, str):
        return value != ""
    return True


def unescape(raw: str) -> str:
    """Decode a JavaScript string literal body (quotes already stripped)."""
    if "\\" not in raw:
        return raw
    out: list[str] = []
    i = 0
    end = len(raw)
    while i < end:
        char = raw[i]
        if char != "\\" or i + 1 >= end:
            out.append(char)
            i += 1
            continue
        code = raw[i + 1]
        i += 2
        if code == "u":
            if i < end and raw[i] == "{":
                close = raw.index("}", i)
                out.append(chr(int(raw[i + 1 : close], 16)))
                i = close + 1
            else:
                out.append(chr(int(raw[i : i + 4], 16)))
                i += 4
        elif code == "x":
            out.append(chr(int(raw[i : i + 2], 16)))
            i += 2
        else:
            out.append(_SIMPLE_ESCAPES.get(code, code))
    return "".join(out)


def parse_number(text: str) -> int | float:
    """Parse a JavaScript numeric literal.

    Integer literals stay integers; ``1e3`` becomes a float here and is narrowed
    back to ``1000`` by :func:`extract.values.to_json`, so the exported JSON is
    stable across versions.
    """
    body = text.replace("_", "")
    if body.endswith(("n", "N")):  # BigInt
        body = body[:-1]
    if _HEX.match(body):
        return int(body, 16)
    if _OCT.match(body):
        return int(body, 8)
    if _BIN.match(body):
        return int(body, 2)
    if _LEGACY_OCT.match(body):
        return int(body, 8)
    if "." in body or "e" in body or "E" in body:
        return float(body)
    return int(body)


class Evaluator:
    """Evaluates the JavaScript data subset against a mutable scope.

    Args:
        scope: Local variable bindings. Mutated by ``var``/assignment statements.
        collectors: Engine methods to stand in for, keyed by method name. A call
            to ``G.addNewMonster(a, b)`` dispatches to ``collectors["addNewMonster"]``.
        section: Name of the section being evaluated, used in error messages.
    """

    def __init__(
        self,
        scope: dict[str, Any] | None = None,
        collectors: dict[str, Collector] | None = None,
        section: str | None = None,
    ) -> None:
        self.scope: dict[str, Any] = scope if scope is not None else {}
        self.collectors: dict[str, Collector] = collectors or {}
        self.section = section

    # ------------------------------------------------------------------
    # Expressions
    # ------------------------------------------------------------------

    def evaluate(self, node: Node) -> Any:
        """One parse node, evaluated by the handler named after its type.

        Dispatch is by attribute lookup rather than a table, so adding support
        for a construct is adding one ``_eval_<type>`` method and nothing else.

        Raises:
            UnsupportedConstruct: If there is no handler, carrying the node type,
                a snippet and the offset. Never returns a partial value: a
                section that half-evaluated would be recorded as data.
        """
        handler = getattr(self, f"_eval_{node.type}", None)
        if handler is None:
            raise UnsupportedConstruct(
                node.type, _snippet(node), node.start_byte, self.section
            )
        traced = reading.current()
        if traced is None:
            return handler(node)
        # Traced: the outermost evaluation gives the value, so only it is logged.
        traced.evaluating += 1
        try:
            value = handler(node)
        finally:
            traced.evaluating -= 1
        if traced.evaluating == 0:
            reading.log(node, value)
        return value

    def _unsupported(self, node: Node) -> UnsupportedConstruct:
        return UnsupportedConstruct(
            node.type, _snippet(node), node.start_byte, self.section
        )

    def _field(self, node: Node, name: str) -> Node:
        child = node.child_by_field_name(name)
        if child is None:
            raise self._unsupported(node)
        return child

    def _eval_array(self, node: Node) -> list[Any]:
        return [self.evaluate(child) for child in node.named_children]

    def _eval_object(self, node: Node) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for pair in node.named_children:
            if pair.type != "pair":
                raise self._unsupported(pair)
            result[self._key(self._field(pair, "key"))] = self.evaluate(
                self._field(pair, "value")
            )
        return result

    def _key(self, node: Node) -> str:
        if node.type in {"property_identifier", "identifier"}:
            return nodes.own_text(node)
        if node.type == "string":
            return self._eval_string(node)
        if node.type == "number":
            return str(parse_number(nodes.own_text(node)))
        raise self._unsupported(node)

    def _eval_string(self, node: Node) -> str:
        body = nodes.own_text(node)
        if len(body) >= 2 and body[0] in "\"'`" and body[-1] == body[0]:
            body = body[1:-1]
        return unescape(body)

    def _eval_template_string(self, node: Node) -> str:
        if any(child.type == "template_substitution" for child in node.named_children):
            raise self._unsupported(node)
        return self._eval_string(node)

    def _eval_number(self, node: Node) -> int | float:
        return parse_number(nodes.own_text(node))

    def _eval_true(self, node: Node) -> bool:
        return True

    def _eval_false(self, node: Node) -> bool:
        return False

    def _eval_null(self, node: Node) -> None:
        return None

    def _eval_undefined(self, node: Node) -> None:
        return None

    def _eval_parenthesized_expression(self, node: Node) -> Any:
        return self.evaluate(node.named_children[0])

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

    def _eval_identifier(self, node: Node) -> Any:
        name = nodes.own_text(node)
        if name in self.scope:
            return self.scope[name]
        if name == "undefined":
            return None
        raise UnknownIdentifier(name, self.section)

    def _eval_new_expression(self, node: Node) -> Any:
        # The only constructor the data uses is the Haxe StringMap, which the
        # minifier renames per build -- so the key is "takes no arguments"
        # rather than the mangled name.
        arguments = node.child_by_field_name("arguments")
        if arguments is None or not arguments.named_children:
            return HaxeMap()
        raise self._unsupported(node)

    def _eval_member_expression(self, node: Node) -> Any:
        target = self.evaluate(self._field(node, "object"))
        return self._member(node, target, nodes.own_text(self._field(node, "property")))

    def _eval_subscript_expression(self, node: Node) -> Any:
        target = self.evaluate(self._field(node, "object"))
        index = self.evaluate(self._field(node, "index"))
        return self._member(node, target, index)

    def _member(self, node: Node, target: Any, key: Any) -> Any:
        if isinstance(target, MapReserved):
            return None
        if isinstance(target, HaxeMap):
            if key == "h":
                return target.h
            raise self._unsupported(node)
        if isinstance(target, dict):
            return target[str(key)] if str(key) in target else target[key]
        if isinstance(target, (list, str)):
            if key == "length":
                return len(target)
            return target[int(key)]
        raise self._unsupported(node)

    def _eval_call_expression(self, node: Node) -> Any:
        callee = self._field(node, "function")
        arguments = [
            self.evaluate(child)
            for child in self._field(node, "arguments").named_children
        ]
        if callee.type in {"member_expression", "subscript_expression"}:
            method = nodes.own_text(
                self._field(
                    callee, "property" if callee.type == "member_expression" else "index"
                )
            )
            if method in self.collectors:
                return self.collectors[method](*arguments)
            target = self.evaluate(self._field(callee, "object"))
            return self._invoke(node, target, method, arguments)
        if callee.type == "identifier":
            name = nodes.own_text(callee)
            if name in self.collectors:
                return self.collectors[name](*arguments)
        raise self._unsupported(node)

    def _invoke(self, node: Node, target: Any, method: str, args: list[Any]) -> Any:
        # Extension point for shims that model a fluent chain, such as the
        # dialogue builder: `addDialogueFor(x).addLine_None({...}).addLine_...`
        js_call = getattr(target, "js_call", None)
        if callable(js_call):
            return js_call(method, args)
        if isinstance(target, str):
            if method == "split":
                if not args or args[0] is None:
                    return [target]
                # JavaScript splits into characters on an empty separator;
                # Python raises.
                return list(target) if args[0] == "" else target.split(args[0])
            if method == "toUpperCase":
                return target.upper()
            if method == "toLowerCase":
                return target.lower()
            if method == "trim":
                return target.strip()
            if method == "replace" and len(args) == 2:
                return target.replace(args[0], args[1], 1)
            if method == "concat":
                return target + "".join(_js_str(a) for a in args)
        if isinstance(target, list):
            if method == "concat":
                merged = list(target)
                for arg in args:
                    merged.extend(arg if isinstance(arg, list) else [arg])
                return merged
            if method == "join":
                return (args[0] if args else ",").join(_js_str(x) for x in target)
            if method == "slice":
                return target[args[0] if args else None : args[1] if len(args) > 1 else None]
        raise self._unsupported(node)

    # ------------------------------------------------------------------
    # Statements
    # ------------------------------------------------------------------

    def run_body(self, block: Node) -> Any:
        """Execute a function body and return whatever it returns.

        Handles the declaration/assignment/return subset used by the ``new l()``
        sections and the ``make`` functions. Reference semantics come from Python,
        which matters for the item definitions: they alias one map into another and
        then rebind the variable to a fresh map.
        """
        for statement in block.named_children:
            outcome = self._exec(statement)
            if outcome is not _NO_RETURN:
                return outcome
        return None

    def _exec(self, node: Node) -> Any:
        if node.type in {"variable_declaration", "lexical_declaration"}:
            for declarator in node.named_children:
                if declarator.type != "variable_declarator":
                    raise self._unsupported(declarator)
                value_node = declarator.child_by_field_name("value")
                self.scope[nodes.own_text(self._field(declarator, "name"))] = (
                    self.evaluate(value_node) if value_node is not None else None
                )
            return _NO_RETURN
        if node.type == "expression_statement":
            self._exec_expression(node.named_children[0])
            return _NO_RETURN
        if node.type == "return_statement":
            if not node.named_children:
                return None
            return self.evaluate(node.named_children[0])
        if node.type == "empty_statement":
            return _NO_RETURN
        if node.type == "comment":
            return _NO_RETURN
        raise self._unsupported(node)

    def _exec_expression(self, node: Node) -> None:
        if node.type == "assignment_expression":
            self._assign(self._field(node, "left"), self.evaluate(self._field(node, "right")))
            return
        if node.type == "sequence_expression":
            for child in node.named_children:
                self._exec_expression(child)
            return
        if node.type == "parenthesized_expression":
            # Older bundles write whole `make` bodies as one comma-expression of
            # parenthesised assignments:
            #     (t.h.displayName = "ERROR"), (t.h.sellPrice = 0), ...
            # rather than as separate statements. Same meaning, different shape.
            self._exec_expression(node.named_children[0])
            return
        # A bare call, e.g. `G.addNewMonster("ForgeA", {...})`.
        self.evaluate(node)

    def _assign(self, target: Node, value: Any) -> None:
        if target.type == "identifier":
            self.scope[nodes.own_text(target)] = value
            return
        if target.type in {"member_expression", "subscript_expression"}:
            is_member = target.type == "member_expression"
            key_node = self._field(target, "property" if is_member else "index")
            key = nodes.own_text(key_node) if is_member else self.evaluate(key_node)
            container = self.evaluate(self._field(target, "object"))
            if isinstance(container, HaxeMap):
                # Entries go through the `.h` backing object; a Haxe map has no
                # other assignable properties.
                raise self._unsupported(target)
            if isinstance(container, dict):
                container[str(key)] = value
                return
            if isinstance(container, list):
                index = int(key)
                while len(container) <= index:
                    container.append(None)
                container[index] = value
                return
        raise self._unsupported(target)


class _NoReturn:
    """Sentinel meaning "this statement did not return"."""

    __slots__ = ()

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return "<no return>"


_NO_RETURN = _NoReturn()
#: What a statement gives when it does not return: a subclass running its own statements compares to it.
NO_RETURN = _NO_RETURN


def _js_str(value: Any) -> str:
    """Render a value the way JavaScript's ``String()`` would."""
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


