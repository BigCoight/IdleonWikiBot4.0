"""Recognise a JavaScript idiom and render what it actually asks.

The compiler has no `in` operator to reach for, so a membership test is spelled
as an index compared against a sentinel; it has no `str()`, so a coercion is
spelled as a concatenation with the empty string. Rendering those literally is
faithful and useless -- the reader is left to translate an idiom back into the
question it stands for, which is the job this module does instead.

Every recogniser here answers from the parse tree rather than from rendered
text, and that is the point of the split (decision 46): the operator, which side
the literal sits on, and what type the receiver is are all questions the tree can
answer and a line of text cannot.

Nothing here widens to fit an awkward case. Where the tree does not settle the
question -- an `.indexOf` whose receiver could be a string or an array -- the site
is rendered exactly as it was and counted as residue, which is what the residue
count is for.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.logic.rewrite_base import (
    FLIPPED,
    NodeRenderer,
    _is_empty_string,
    _unwrap,
)


class Idioms(NodeRenderer):
    """The JavaScript idioms this rewrite reads back into plain questions."""

    def _string_coercion(self, left: Node, right: Node) -> str | None:
        """`"" + x` as `str(x)`, whichever side the empty string sits on.

        The parentheses the compiler wraps it in go on their own:
        `_n_parenthesized_expression` judges by what came out rather than by what
        went in, and a rendered call needs none.
        """
        for empty, value in ((left, right), (right, left)):
            if _is_empty_string(empty):
                return f"str({self._node(value)})"
        return None

    def _identity(self, left: Node, right: Node, operator: str) -> str | None:
        """Drop an operand that cannot change the value: `* 1`, `/ 1`, `+ 0`, `- 0`.

        Detection is on the literal *node*, not on rendered text, and that is the
        whole point of doing it here. The survey probe matching the characters
        `* 1` also caught `* 1.5`, and one matching `1 *` caught the `1` ending
        `AFKgetDN1`. Here the operand must be a `number` node reading exactly `1`
        or `0`, so neither can happen -- and a signed `-1` parses as a unary minus
        over a number, so `-1 * t` never matches either.

        `-` and `/` do not commute, so only the right operand is considered.
        String concatenation is excluded outright: `"abc" + 0` is `"abc0"`.
        """
        if left.type == "string" or right.type == "string":
            return None
        if operator in ("*", "+"):
            unit = "1" if operator == "*" else "0"
            for other, literal in ((left, right), (right, left)):
                if literal.type == "number" and self.text(literal) == unit:
                    return self._node(other)
        elif operator in ("/", "-"):
            unit = "1" if operator == "/" else "0"
            if right.type == "number" and self.text(right) == unit:
                return self._node(left)
        return None

    def _index_test(self, left: Node, right: Node, operator: str) -> str | None:
        """An `.indexOf` compared against `-1` or `0`, as what it really asks.

        `-1 != x.indexOf(y)` and `x.indexOf(y) >= 0` are both `y in x`. Against
        `0` the answer depends on the receiver's type -- `== 0` is "starts with"
        for a string and "is the first element" for an array -- so the prefix
        form only fires where the receiver is provably a string. Where it is not,
        the site is rendered exactly as it was and counted as residue, which is
        what the count is for.

        An `.indexOf` compared against nothing is not a membership test at all;
        it is asking *where* something is, and 38 of the corpus's 46 sites use
        the answer as a subscript. Those are left alone.
        """
        for call, literal, op in (
            (left, right, operator),
            (right, left, FLIPPED.get(operator, operator)),
        ):
            found = self._index_of(call)
            if found is None:
                continue
            receiver, obj, arg = found
            if self._is_negative_one(literal):
                return {"!=": f"{arg} in {obj}", "==": f"{arg} not in {obj}"}.get(op)
            if literal.type != "number" or self.text(literal) != "0":
                return None
            if op == ">=":
                return f"{arg} in {obj}"
            if op == "<":
                return f"{arg} not in {obj}"
            if op in ("==", "!=") and self._is_string_expression(receiver):
                prefix = f"{obj}.startswith({arg})"
                return prefix if op == "==" else f"not {prefix}"
            return None
        return None

    def _is_string_expression(self, node: Node) -> bool:
        """Whether a node provably renders as a string.

        Two shapes prove it without knowing the game's own types: a string
        literal, and the compiler's `"" + x` coercion. `t.indexOf("Crystal")` may
        well be a string too, but nothing available here shows that, and a
        `startswith` on an array would be a confident lie.
        """
        inner = _unwrap(node)
        if inner.type == "string":
            return True
        if inner.type != "binary_expression":
            return False
        op = self._field(inner, "operator")
        if op is None or self.text(op) != "+":
            return False
        sides = (self._field(inner, "left"), self._field(inner, "right"))
        return any(side is not None and _is_empty_string(side) for side in sides)

    def _object_keys(self, node: Node) -> str | None:
        """The rendered argument of an `Object.keys(x)` call, else None."""
        if node.type != "call_expression":
            return None
        callee = self._field(node, "function")
        arguments = self._field(node, "arguments")
        if callee is None or arguments is None or callee.type != "member_expression":
            return None
        owner = self._field(callee, "object")
        prop = self._field(callee, "property")
        args = arguments.named_children
        if owner is None or prop is None or len(args) != 1:
            return None
        if self.text(owner) != "Object" or self.text(prop) != "keys":
            return None
        return self._node(args[0])

    def _is_negative_one(self, node: Node) -> bool:
        if node.type != "unary_expression":
            return False
        op = self._field(node, "operator")
        arg = self._field(node, "argument")
        return (
            op is not None
            and arg is not None
            and self.text(op) == "-"
            and arg.type == "number"
            and self.text(arg) == "1"
        )

    def _index_of(self, node: Node) -> tuple[Node, str, str] | None:
        """The (receiver node, object, argument) of an `X.indexOf(Y)` call.

        The node comes back alongside its rendering because the prefix test has
        to ask what type the receiver is, and only the tree can answer that.
        """
        if node.type != "call_expression":
            return None
        callee = self._field(node, "function")
        arguments = self._field(node, "arguments")
        if callee is None or arguments is None or callee.type != "member_expression":
            return None
        prop = self._field(callee, "property")
        obj = self._field(callee, "object")
        args = arguments.named_children
        if prop is None or obj is None or self.text(prop) != "indexOf" or len(args) != 1:
            return None
        return obj, self._node(obj), self._node(args[0])
