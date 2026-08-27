"""Render an expression node: literals, operators, member access, calls.

Split out of one 729-line class by node category (decision 110's read-in
argument). The handlers are found by name -- :meth:`NodeRenderer._node` looks up
``_n_<node type>`` on ``self`` -- so which module a handler lives in is invisible
at the call site, and the grouping is free to follow what a person would look for.

This one inherits :class:`~logic.rewrite_idioms.Idioms` rather than the bare
renderer because the operator handlers ask it questions: a `==` may be a
membership test, and only the idiom recognisers know.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.logic.rewrite_base import (
    CACHE_CONTAINERS,
    CACHE_PREFIX,
    DATA_CONTAINERS,
    ENGINE_CALLS,
    FLIPPED,
    INDEX_TESTS,
    MATH_FUNCTIONS,
    STATE_ACCESSORS,
    STATE_PREFIX,
    TRANSPARENT_CALLS,
    WORD_OPERATORS,
    _is_atomic,
    _is_num_literal,
    plain_number,
)
from idleonwikibot.logic.rewrite_idioms import Idioms


class Expressions(Idioms):
    """How each kind of expression node is printed."""

    # -- literals ------------------------------------------------------

    def _n_number(self, node: Node) -> str:
        return plain_number(self.text(node))

    def _n_string(self, node: Node) -> str:
        return self.text(node)

    def _n_identifier(self, node: Node) -> str:
        name = self.text(node)
        if name in self._inlined:
            return self._inlined[name]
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

    # -- structure -----------------------------------------------------

    def _n_parenthesized_expression(self, node: Node) -> str:
        rendered = self._node(node.named_children[0])
        # Judge by what came out, not what went in: `(0 | x)` rewrites to
        # `floor(x)`, which needs no parentheses even though the original did.
        return rendered if _is_atomic(rendered) else f"({rendered})"
    def _n_augmented_assignment_expression(self, node: Node) -> str:
        left = self._field(node, "left")
        right = self._field(node, "right")
        op = self._field(node, "operator")
        if left is None or right is None or op is None:
            return " ".join(self.text(node).split())
        return f"{self._node(left)} {self.text(op)} {self._node(right)}"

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
        name = self._node(constructor) if constructor is not None else "?"
        return f"new {name}({args})"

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

        # De-yoda: a literal on the left of a comparison reads backwards -- `9 > i`
        # is the game asking `i < 9`. The operator flips with the operands so the
        # claim is unchanged; the `<=`/`>=` swaps are the ones easy to get wrong
        # under a hurried edit, so they are pinned by tests.
        if operator in FLIPPED and _is_num_literal(left) and not _is_num_literal(right):
            return f"{self._node(right)} {FLIPPED[operator]} {self._node(left)}"

        return f"{self._node(left)} {WORD_OPERATORS.get(operator, operator)} {self._node(right)}"

    def _n_unary_expression(self, node: Node) -> str:
        op = self._field(node, "operator")
        arg = self._field(node, "argument")
        if op is None or arg is None:
            return " ".join(self.text(node).split())
        operator = self.text(op)
        rendered = self._node(arg)
        if operator == "!" and arg.type == "number":
            # `!0` is true, `!1` is false.
            return "false" if rendered == "1" else "true"
        return f"{operator}{rendered}"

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
        left = self._field(node, "left")
        right = self._field(node, "right")
        if left is None or right is None:
            return " ".join(self.text(node).split())
        return f"{self._node(left)} = {self._node(right)}"

    def _n_subscript_expression(self, node: Node) -> str:
        obj = self._field(node, "object")
        index = self._field(node, "index")
        if obj is None or index is None:
            return " ".join(self.text(node).split())
        return f"{self._node(obj)}[{self._node(index)}]"

    def _n_array(self, node: Node) -> str:
        return "[" + ", ".join(self._node(c) for c in node.named_children) + "]"

    # -- the interesting cases -----------------------------------------

    def _n_member_expression(self, node: Node) -> str:
        obj = self._field(node, "object")
        prop = self._field(node, "property")
        if obj is None or prop is None:
            return " ".join(self.text(node).split())
        name = self.text(prop)
        # `.h.` is the Haxe map's backing object; it carries no meaning.
        if name == "h":
            return self._node(obj)
        if name == "length":
            # `Object.keys(x).length` asks how many keys `x` has, which is
            # `len(x)`. The intermediate list of keys is JavaScript's way of
            # counting them, not part of the question.
            keys = self._object_keys(obj)
            return f"len({self._node(obj) if keys is None else keys})"
        rendered = self._node(obj)
        if not rendered:
            return name
        return f"{rendered}.{name}"

    def _n_call_expression(self, node: Node) -> str:
        callee = self._field(node, "function")
        arguments = self._field(node, "arguments")
        if callee is None or arguments is None:
            return " ".join(self.text(node).split())

        args = [self._node(a) for a in arguments.named_children]
        name = self._callee_name(callee)

        # Compiler-inserted conversions: keep only the value.
        if name in TRANSPARENT_CALLS and len(args) == 1:
            return args[0]

        # Reading a named piece of game state reads better as the name itself.
        if name in STATE_ACCESSORS and args:
            attribute = args[0].strip('"')
            self.state.add(attribute)
            shown = self.names.get(attribute, attribute)
            if attribute in DATA_CONTAINERS:
                return shown
            if attribute in CACHE_CONTAINERS:
                return f"{CACHE_PREFIX}{shown}"
            return f"{STATE_PREFIX}{shown}"

        if name.startswith("_customBlock_"):
            plain = name.removeprefix("_customBlock_")
            plain = self.rename.get(plain, plain)
            self.calls.add(plain)
            return f"{plain}({', '.join(args)})"

        if callee.type == "member_expression":
            owner = self._field(callee, "object")
            if owner is not None and self.text(owner) == "Math" and name in MATH_FUNCTIONS:
                return f"{name}({', '.join(args)})"

        keys = self._object_keys(node)
        if keys is not None:
            return f"keys({keys})"

        # Anything still here is named by the game, so it is worth recording as
        # something this rule uses -- unless it is JavaScript's own machinery,
        # which was being listed as game logic in the Uses line of 74 rules.
        if name not in ENGINE_CALLS:
            self.calls.add(name)
        return f"{self._node(callee)}({', '.join(args)})"

    def _callee_name(self, callee: Node) -> str:
        if callee.type == "member_expression":
            prop = self._field(callee, "property")
            return self.text(prop) if prop is not None else ""
        if callee.type == "identifier":
            return self.text(callee)
        return ""
