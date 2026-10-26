"""Running a rule the game writes as statements, over every draw it can make.

:mod:`core.logic.run_rule` runs an expression and the declarations before it.
Some tables are the outcome of a loop instead: a post office box picks its
reward with up to five uniform draws, keeping the first the reward's own
column accepts::

    for (e = 0; 5 > e;) {
        var s = e++;
        n = c.randomInt(1, <rewards on offer>), DNSM.h.PostOfficeDN = n;
        if (s >= rewards[n][2]) break;
    }

:class:`StatementRunner` runs that as written: ``for``, ``if``, ``break``,
blocks, and ``++``/``--``, on top of everything :class:`RuleRunner` runs.
:func:`every_draw` runs it once per sequence of draws the game can make and
weights each outcome by its probability, so **a chance is the game's loop
counted exactly, never a simulation of it and never the loop restated**.

**A draw is bound, never invented.** ``c.randomInt(lo, hi)`` is answered by a
callable bound to ``random.randomInt(...)``, whole and inclusive at both ends
as the engine's is; a draw nothing bound is refused. A loop that has not
finished after :data:`MOST_STEPS` passes is refused rather than run on.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from functools import cache
from typing import Any

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.evaluate_values import js_truthy
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.run_rule import (
    FAMILY,
    RANDOM_CALLS,
    RuleRefused,
    RuleRunner,
    _parsed,
    term_name,
)

#: The most passes one loop may make before the rule is refused.
MOST_STEPS = 10_000


class _Break(Exception):
    """A ``break``: leaves the innermost loop."""


class StatementRunner(RuleRunner):
    """:class:`RuleRunner` with the statements a loop needs.

    Args:
        bindings: As :class:`RuleRunner`; a callable bound to
            ``random.<method>(...)`` answers every call of that draw.
        names: Each node's term name, by the node's id, kept across runs of
            the same parsed statements: a loop run once per draw reads the
            same terms thousands of times, and naming one walks its text.
    """

    def __init__(self, bindings: Mapping[str, Any], names: dict[int, str | None]) -> None:
        super().__init__(bindings)
        self._names = names

    def _bound(self, node: Node) -> tuple[bool, Any]:
        if node.id in self._names:
            name = self._names[node.id]
        else:
            name = self._names[node.id] = term_name(node)
        if name is not None and name in self.bindings:
            return True, self.bindings[name]
        return False, None

    def run_statements(self, block: Node) -> None:
        """Run every statement of ``block``; a ``return`` in it is refused."""
        for statement in block.named_children:
            self._statement(statement)

    def _statement(self, node: Node) -> None:
        kind = node.type
        if kind == "statement_block":
            self.run_statements(node)
        elif kind == "if_statement":
            if js_truthy(self.evaluate(self._field(node, "condition"))):
                self._statement(self._field(node, "consequence"))
            else:
                other = node.child_by_field_name("alternative")
                if other is not None:
                    self._statement(other)
        elif kind == "else_clause":
            self._statement(node.named_children[0])
        elif kind == "for_statement":
            self._loop(node)
        elif kind == "break_statement":
            raise _Break
        elif kind == "return_statement":
            raise RuleRefused("a statement returns; the rule's value is its expression")
        elif kind == "expression_statement":
            self.evaluate(node.named_children[0])
        else:
            self._exec(node)

    def _loop(self, node: Node) -> None:
        """``for (init; condition; step) body``, each part optional."""
        start = node.child_by_field_name("initializer")
        if start is not None:
            if start.type.endswith(("statement", "declaration")):
                self._statement(start)
            else:
                self.evaluate(start)
        condition = node.child_by_field_name("condition")
        step = node.child_by_field_name("increment")
        for _ in range(MOST_STEPS):
            if condition is not None and condition.type != "empty_statement":
                tested = condition.named_children[0] if condition.type == "expression_statement" else condition
                if not js_truthy(self.evaluate(tested)):
                    return
            try:
                self._statement(self._field(node, "body"))
            except _Break:
                return
            if step is not None:
                self.evaluate(step)
        raise RuleRefused(f"a loop ran {MOST_STEPS} passes without ending")

    def _eval_update_expression(self, node: Node) -> Any:
        """``e++`` and ``--e``: the variable changed by one, the old or new value returned."""
        target = self._field(node, "argument")
        if target.type != "identifier":
            raise self._unsupported(node)
        name = nodes.own_text(target)
        old = self.evaluate(target)
        new = old + (1 if "++" in nodes.own_text(node) else -1)
        self.scope[name] = new
        return old if nodes.own_text(node).startswith(name) else new

    def _eval_call_expression(self, node: Node) -> Any:
        callee = node.child_by_field_name("function")
        prop = callee.child_by_field_name("property") if callee is not None else None
        if prop is not None and nodes.own_text(prop) in RANDOM_CALLS:
            draw = self.bindings.get(f"random.{nodes.own_text(prop)}{FAMILY}")
            if callable(draw):
                args = self._field(node, "arguments").named_children
                return draw(*[self.evaluate(one) for one in args])
        return super()._eval_call_expression(node)


#: Term names by node id, per parsed statements and expression (see
#: :class:`StatementRunner`). Node ids are unique within one tree, and each key
#: here has its own trees.
_NAMES: dict[tuple[tuple[str, ...], str], dict[int, str | None]] = {}


@cache
def _parsed_block(statements: tuple[str, ...]) -> tuple[Tree, Node]:
    tree = parse(("{" + "\n".join(statements) + "}").encode())
    return tree, tree.root_node.named_children[0]


def run_statements(
    statements: Sequence[str],
    expression: str,
    inputs: Sequence[str] = (),
    arguments: Sequence[Any] = (),
    bindings: Mapping[str, Any] | None = None,
) -> Any:
    """Run ``statements``, then return what ``expression`` reads.

    Raises:
        RuleRefused: If a term is unbound, a construct is not run, or a loop
            does not end.
    """
    scope: dict[str, Any] = dict(bindings or {})
    scope.update(zip(inputs, arguments, strict=False))
    _tree, block = _parsed_block(tuple(statements))
    _expression_tree, node = _parsed(expression)
    names = _NAMES.setdefault((tuple(statements), expression), {})
    try:
        runner = StatementRunner(scope, names)
        runner.run_statements(block)
        return runner.evaluate(node)
    except (ExtractionError, KeyError, IndexError, TypeError, ZeroDivisionError) as error:
        raise RuleRefused(f"{type(error).__name__}: {error}") from error


def every_draw[T](run: Callable[[Callable[[float, float], int]], T]) -> list[tuple[float, T]]:
    """Every outcome of ``run`` with its probability, over every sequence of draws.

    ``run`` is handed the draw to bind to ``random.randomInt(...)``: whole,
    ``lo`` to ``hi`` inclusive, each value equally likely. Each sequence of
    draws the rule can make is run once; the probabilities sum to 1.
    """
    outcomes: list[tuple[float, T]] = []
    waiting: list[list[int]] = [[]]
    while waiting:
        path = waiting.pop()
        taken: list[tuple[int, int, int]] = []

        def draw(low: float, high: float, path: list[int] = path,
                 taken: list[tuple[int, int, int]] = taken) -> int:
            lo, hi = int(low), int(high)
            if hi < lo:
                raise RuleRefused(f"a draw from {lo} to {hi} has no value")
            value = path[len(taken)] if len(taken) < len(path) else lo
            taken.append((lo, hi, value))
            return value

        result = run(draw)
        chance = 1.0
        for lo, hi, _value in taken:
            chance /= hi - lo + 1
        outcomes.append((chance, result))
        chosen = [value for _lo, _hi, value in taken]
        for at in range(len(path), len(taken)):
            lo, hi, _value = taken[at]
            waiting.extend(chosen[:at] + [other] for other in range(lo + 1, hi + 1))
    return outcomes
