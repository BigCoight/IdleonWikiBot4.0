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

from collections.abc import Callable

from tree_sitter import Node

from idleonwikibot.core.extract import nodes, reading
from idleonwikibot.core.extract.errors import UnknownIdentifier, UnsupportedConstruct
from idleonwikibot.core.extract.evaluate_body import _Body
from idleonwikibot.core.extract.evaluate_calls import _Calls
from idleonwikibot.core.extract.evaluate_operators import _Operators
from idleonwikibot.core.extract.evaluate_values import (
    Collector,
    parse_number,
    unescape,
)
from idleonwikibot.core.extract.evaluated import Evaluated


def _snippet(node: Node, limit: int = 160) -> str:
    body = " ".join(nodes.own_text(node).split())
    return body if len(body) <= limit else body[: limit - 1] + "…"


class Evaluator(_Operators, _Calls, _Body):
    """Evaluates the JavaScript data subset against a mutable scope.

    Args:
        scope: Local variable bindings. Mutated by ``var``/assignment statements.
        collectors: Engine methods to stand in for, keyed by method name. A call
            to ``G.addNewMonster(a, b)`` dispatches to ``collectors["addNewMonster"]``.
        section: Name of the section being evaluated, used in error messages.
    """

    def __init__(
        self,
        scope: dict[str, Evaluated] | None = None,
        collectors: dict[str, Collector] | None = None,
        section: str | None = None,
    ) -> None:
        self.scope: dict[str, Evaluated] = scope if scope is not None else {}
        self.collectors: dict[str, Collector] = collectors or {}
        self.section = section

    # ------------------------------------------------------------------
    # Expressions
    # ------------------------------------------------------------------

    def evaluate(self, node: Node) -> Evaluated:
        """One parse node, evaluated by the handler named after its type.

        Dispatch is by attribute lookup rather than a table, so adding support
        for a construct is adding one ``_eval_<type>`` method and nothing else.

        Raises:
            UnsupportedConstruct: If there is no handler, carrying the node type,
                a snippet and the offset. Never returns a partial value: a
                section that half-evaluated would be recorded as data.
        """
        handler: Callable[[Node], Evaluated] | None = getattr(self, f"_eval_{node.type}", None)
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

    def _eval_array(self, node: Node) -> list[Evaluated]:
        return [self.evaluate(child) for child in node.named_children]

    def _eval_object(self, node: Node) -> dict[str, Evaluated]:
        result: dict[str, Evaluated] = {}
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

    def _eval_parenthesized_expression(self, node: Node) -> Evaluated:
        return self.evaluate(node.named_children[0])


    def _eval_identifier(self, node: Node) -> Evaluated:
        name = nodes.own_text(node)
        if name in self.scope:
            return self.scope[name]
        if name == "undefined":
            return None
        raise UnknownIdentifier(name, self.section)


    # ------------------------------------------------------------------
    # Statements
    # ------------------------------------------------------------------


