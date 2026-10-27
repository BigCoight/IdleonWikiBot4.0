"""Render an expression node's literals and operators: numbers, strings, functions, `new`, binary, ternary, assignment and subscript.

Handlers are found by name (``_n_<node type>``), so this module and :mod:`~logic.rewrite_expressions` share one renderer.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.logic.rewrite_base import (
    FLIPPED,
    INDEX_TESTS,
    WORD_OPERATORS,
    _is_atomic,
    _is_num_literal,
    _span,
    plain_number,
)
from idleonwikibot.core.logic.rewrite_idioms import Idioms

#: How many equality tests an `||` chain needs before it is folded into a
#: membership test. Two reads perfectly well as `a == 1 or a == 2`; the corpus
#: reaches 30, which does not.
_MEMBERS = 4


class Operators(Idioms):
    """How literal and operator nodes are printed."""

    def _n_number(self, node: Node) -> str:
        return plain_number(self.text(node))

    def _n_string(self, node: Node) -> str:
        return self.text(node)

    def _n_identifier(self, node: Node) -> str:
        name = self.text(node)
        substituted = self._substituted(node)
        if substituted is not None:
            return substituted
        # An input's name is per-rule and beats the global table: `t` means one
        # thing in this branch and another in the next, which is exactly what a
        # global rename could not express.
        if name in self.inputs:
            return self.inputs[name]
        return self.names.get(name, name)

    def _n_true(self, node: Node) -> str:
        return "true"

    def _n_false(self, node: Node) -> str:
        return "false"

    def _n_null(self, node: Node) -> str:
        return "null"

    def _n_undefined(self, node: Node) -> str:
        return "undefined"

    def _n_parenthesized_expression(self, node: Node) -> str:
        rendered = self._node(node.named_children[0])
        # Judge by what came out, not what went in: `(0 | x)` rewrites to
        # `floor(x)`, which needs no parentheses even though the original did.
        return rendered if _is_atomic(rendered) else f"({rendered})"

    def _n_augmented_assignment_expression(self, node: Node) -> str:
        """`x += v` where its value is used, bracketed like any assignment."""
        left = self._field(node, "left")
        right = self._field(node, "right")
        op = self._field(node, "operator")
        if left is None or right is None or op is None:
            return " ".join(self.text(node).split())
        return f"({self._node(left)} {self.text(op)} {self._node(right)})"

    def _n_function_expression(self, node: Node) -> str:
        """A function used as a value, where no statement can hold it as a block.

        One line: its parameters, then its statements joined by `;`. Printed
        raw it was the compiler's JavaScript.
        """
        parameters = self._field(node, "parameters")
        body = self._field(node, "body")
        names = (
            ", ".join(self.text(one) for one in parameters.named_children)
            if parameters is not None
            else ""
        )
        if body is None:
            return f"function({names})"
        rendered = self._node(body) if body.type == "statement_block" else self._node(body)
        joined = "; ".join(line.strip() for line in rendered.split("\n") if line.strip())
        return f"function({names}): {joined}" if joined else f"function({names})"

    def _n_arrow_function(self, node: Node) -> str:
        return self._n_function_expression(node)

    def _n_update_expression(self, node: Node) -> str:
        return " ".join(self.text(node).split())

    def _n_new_expression(self, node: Node) -> str:
        constructor = self._field(node, "constructor")
        arguments = self._field(node, "arguments")
        args = (
            ", ".join(self._node(a) for a in arguments.named_children)
            if arguments is not None
            else ""
        )
        engine = self._receiver(constructor)
        if engine:
            # `new l()` is a `haxe.ds.StringMap` because the bundle registers it
            # as one, so this is a reading rather than a guess.
            return f"new {engine}({args})"
        name = self._node(constructor) if constructor is not None else "?"
        return f"new {name}({args})"

    def _membership(self, node: Node) -> str | None:
        """An `||` chain of equality tests on one name, as `x in (a, b, c)`.

        Only when **every** arm tests the same subject against a literal. One
        arm asking something else makes the chain a different question, and
        folding the rest of it would hide that arm inside a list where a reader
        would never look for it. Nine rules qualify; the longest asks 30 times.

        The subject is compared as rendered text rather than by node, because
        `save.X[0]` written twice is two nodes and one subject.
        """
        arms = _or_arms(node)
        if len(arms) < _MEMBERS:
            return None
        subject: str | None = None
        values: list[str] = []
        for arm in arms:
            left = self._field(arm, "left")
            right = self._field(arm, "right")
            operator = self._field(arm, "operator")
            if left is None or right is None or operator is None:
                return None
            if self.text(operator) != "==":
                return None
            # Either side may hold the literal; the de-yoda below has not run.
            if _is_num_literal(right) and not _is_num_literal(left):
                name, value = self._node(left), self._node(right)
            elif _is_num_literal(left) and not _is_num_literal(right):
                name, value = self._node(right), self._node(left)
            else:
                return None
            if subject is None:
                subject = name
            elif name != subject:
                return None
            values.append(value)
        if subject is None:
            return None
        return f"{subject} in ({', '.join(values)})"

    def _n_binary_expression(self, node: Node) -> str:
        left = self._field(node, "left")
        right = self._field(node, "right")
        op = self._field(node, "operator")
        if left is None or right is None or op is None:
            return " ".join(self.text(node).split())
        operator = self.text(op)

        # `x | 0` and `0 | x` are the compiler's integer cast.
        if operator == "|":
            for a, b in ((left, right), (right, left)):
                if b.type == "number" and self.text(b) == "0":
                    return f"floor({self._node(a)})"

        # `"" + x` is the compiler coercing a value to a string, which is what
        # `str(x)` says.
        if operator == "+":
            coerced = self._string_coercion(left, right)
            if coerced is not None:
                return coerced

        # `x * 1` and `x + 0` say nothing, so they go.
        identity = self._identity(left, right, operator)
        if identity is not None:
            return identity

        # `-1 != x.indexOf(y)` is a membership test the compiler spelled with an
        # index. `y in x` is what it means, and reads as what a person would ask.
        if operator in INDEX_TESTS:
            index_test = self._index_test(left, right, operator)
            if index_test is not None:
                return index_test

        # `t == 32 || t == 1 || t == 6 || ...` asks one question, and asks it
        # once per value. `Summoning.VaultUpgBonus` spells it 30 times in a row
        # -- including `t == 999` twice, which is the game's own duplicate and
        # is kept, because dropping it would be editing the game rather than
        # reading it. The order is the game's too.
        if operator == "||":
            members = self._membership(node)
            if members is not None:
                return members

        # De-yoda: a literal on the left of a comparison reads backwards -- `9 > i`
        # is the game asking `i < 9`. The operator flips with the operands so the
        # claim is unchanged; the `<=`/`>=` swaps are the ones easy to get wrong
        # under a hurried edit, so they are pinned by tests.
        if operator in FLIPPED and _is_num_literal(left) and not _is_num_literal(right):
            return f"{self._node(right)} {FLIPPED[operator]} {self._node(left)}"

        return f"{self._node(left)} {WORD_OPERATORS.get(operator, operator)} {self._node(right)}"

    def _n_ternary_expression(self, node: Node) -> str:
        condition = self._field(node, "condition")
        consequence = self._field(node, "consequence")
        alternative = self._field(node, "alternative")
        if condition is None or consequence is None or alternative is None:
            return " ".join(self.text(node).split())
        return (
            f"if {self._node(condition)} "
            f"then {self._node(consequence)} "
            f"else {self._node(alternative)}"
        )

    def _n_assignment_expression(self, node: Node) -> str:
        """An assignment where its value is used: bracketed, or its target.

        **Value position only.** A statement reaches
        :meth:`_assignment_text` instead. Here the assignment's value is read by
        whatever holds it, and printed bare it gave `if null == r = temp = e = 0:`
        -- a comparison against `r` followed by three assignments, which is not
        what the game does and not anything at all. Bracketed it is
        `null == (r = temp = e = 0)`. One already printed on its own line
        above the statement is its target.
        """
        lifted = self._lifted.get(_span(node))
        if lifted is not None:
            return lifted
        return f"({self._assignment_text(node)})"

    def _target(self, node: Node) -> str:
        """Render the left of an assignment: a place, never a value."""
        if node.type == "identifier":
            name = self.text(node)
            if self._substituted(node) is not None:
                return self.inputs.get(name, self.names.get(name, name))
        return self._node(node)

    def _n_subscript_expression(self, node: Node) -> str:
        obj = self._field(node, "object")
        index = self._field(node, "index")
        if obj is None or index is None:
            return " ".join(self.text(node).split())
        return f"{self._node(obj)}[{self._node(index)}]"

    def _n_array(self, node: Node) -> str:
        return "[" + ", ".join(self._node(c) for c in node.named_children) + "]"


def _or_arms(node: Node) -> list[Node]:
    """Every operand of one `||` chain, left to right.

    The chain nests to the left -- `((a || b) || c)` -- so this walks down the
    left spine. An arm that is itself a bracketed `||` is *not* flattened: the
    game wrote the bracket, and a chain it groups may not be the same question.
    """
    arms: list[Node] = []
    current: Node | None = node
    while (
        current is not None
        and current.type == "binary_expression"
        and current.child_by_field_name("operator") is not None
        and current.child_by_field_name("operator").text == b"||"  # type: ignore[union-attr]
    ):
        right = current.child_by_field_name("right")
        if right is None:
            return []
        arms.append(right)
        current = current.child_by_field_name("left")
    if current is None:
        return []
    arms.append(current)
    return list(reversed(arms))
