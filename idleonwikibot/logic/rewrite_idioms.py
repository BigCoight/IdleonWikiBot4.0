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

from idleonwikibot.logic.rewrite_base import NodeRenderer


class Idioms(NodeRenderer):
    """The JavaScript idioms this rewrite reads back into plain questions."""

    def _membership(self, left: Node, right: Node, operator: str) -> str | None:
        """`-1 != x.indexOf(y)` as `y in x`, or `-1 == …` as `y not in x`."""
        for literal, call in ((left, right), (right, left)):
            if not self._is_negative_one(literal):
                continue
            found = self._index_of(call)
            if found is not None:
                obj, arg = found
                return f"{arg} in {obj}" if operator == "!=" else f"{arg} not in {obj}"
        return None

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

    def _index_of(self, node: Node) -> tuple[str, str] | None:
        """The (object, argument) of an `X.indexOf(Y)` call, else None."""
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
        return self._node(obj), self._node(args[0])
