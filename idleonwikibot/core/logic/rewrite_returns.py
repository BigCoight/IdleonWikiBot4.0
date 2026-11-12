"""Render a `return`, and the statements the compiler welded onto its value.

`return (a, b, x ? (c, v) : w)` runs `a` and `b`, then chooses. The compiler
writes it as one expression; a reader needs the statements first and a
`return` where the value is. The same holds for an arm a dispatch key selects,
which is the function's value as surely as a `return` is.

Split from :mod:`logic.rewrite_statements`, whose other statements print what
the bundle wrote; these unweld what it folded.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.logic.blocks import split_assignment
from idleonwikibot.core.logic.rewrite_base import _indent, _unwrap
from idleonwikibot.core.logic.rewrite_effects import Effects


class Returns(Effects):
    """How a returned value, and what runs before it, is printed."""

    def _n_return_statement(self, node: Node) -> str:
        if not node.named_children:
            return "return"
        child = node.named_children[0]
        # `return (a, b, c)` runs a and b for their effects and returns c. The
        # comma operator is the compiler welding statements onto the returned
        # value; splitting them back out is the same lift as a sequence condition.
        if child.type == "sequence_expression":
            return self._returned(child)
        if child.type == "ternary_expression" and self._unfolds(child):
            return self._returned_branches(child)
        lifted = self._lift_first(child)
        return f"{lifted}return {self._node(child)}"

    def _returned_value(self, node: Node) -> str:
        """An expression that is the function's value, as the `return` it is.

        A ternary arm reaches here: the dispatch key selected it, and it is the
        function's answer. A comma list runs its statements first, as a real
        `return (a, b)` does; anything else is returned after what it assigns
        before it reads anything.
        """
        if _unwrap(node).type == "sequence_expression":
            return self._returned(node)
        return f"{self._lift_first(node)}return {self._node(node)}"

    def _branch_runs_statements(self, node: Node) -> bool:
        """Whether either arm of a `?:` is a comma list rather than a value.

        `return x ? (a, b, v) : w` is an if/else the compiler wrote inline, and
        printing it inline puts *statements* after the word `then` -- an
        indented block inside a bracket opened on the `return` line, which is a
        shape a reader cannot follow at all. Measured on 1.20b: **11 rules**,
        and it is where every surviving `cache.DNSM = cache.DNSM` lived, because
        a statement stranded inside an expression never reaches the peephole
        that drops one.
        """
        for label in ("consequence", "alternative"):
            branch = self._field(node, label)
            if branch is None:
                continue
            if _unwrap(branch).type == "sequence_expression":
                return True
            if branch.type == "ternary_expression" and self._branch_runs_statements(
                branch
            ):
                return True
        return False

    def _unfolds(self, node: Node) -> bool:
        """Whether a returned `?:` should be written as if/elif rather than shown.

        Two reasons, and either is enough. An arm that runs statements has to
        be unfolded whatever its length, because printing it inline puts an
        indented block inside a bracket opened on the `return` line
        (:meth:`_branch_runs_statements`). A ladder of three or more arms is
        unfolded because of what it does to the line: `Minehead.Button_uHave`
        chains 59 of them and came out as a single 2,568-character line reading
        `if t == 0 then ... else if t == 1 then ... else if t == 2 then ...`.

        Two arms are left alone. `if x then a else b` is a choice between two
        values, it fits on a line, and unfolding it into four would be spending
        a reader's attention to say less.
        """
        return self._branch_runs_statements(node) or _ladder_arms(node) >= _LADDER

    def _returned_branches(self, node: Node) -> str:
        """One `?:` whose arms run statements, as the if/else it always was.

        Each arm keeps its own statements and ends in its own `return`, so the
        value is where a reader looks for it. An arm that is itself such a `?:`
        chains to `elif`, the way :meth:`_statement` already flattens one.
        """
        condition = self._field(node, "condition")
        consequence = self._field(node, "consequence")
        alternative = self._field(node, "alternative")
        if condition is None or consequence is None or alternative is None:
            return f"return {self._node(node)}"
        out = f"if {self._node(condition)}:\n{_indent(self._returned(consequence))}"
        # Once a ladder is being unfolded, the whole of it unfolds. Chaining
        # only the arms that themselves qualify would open a ladder at the top
        # and leave the remaining 58 arms inline on one line below it, which is
        # the shape this is here to get rid of.
        if alternative.type == "ternary_expression":
            return out + "\nel" + self._returned_branches(alternative)
        return out + f"\nelse:\n{_indent(self._returned(alternative))}"

    def _returned(self, node: Node) -> str:
        """What a `return` reaches: its statements, then the value.

        Called for the whole returned expression and again for each arm of a
        `?:`, which is what lets `return (a, b, x ? (c, v) : w)` come out as
        three statements and an if/else rather than as a bracket opened on the
        `return` line and closed six lines below it.
        """
        inner = _unwrap(node)
        if inner.type == "ternary_expression" and self._unfolds(inner):
            return self._returned_branches(inner)
        if inner.type != "sequence_expression":
            return f"return {self._node(inner)}"
        *lifted, last = inner.named_children
        prefix = "".join(
            f"{rendered}\n"
            for rendered in (self._statement(one) for one in lifted)
            if rendered and not _writes_nothing(rendered)
        )
        return f"{prefix}{self._returned(last)}"


#: How many arms a returned ternary ladder needs before it is written as
#: if/elif instead of shown as one value. Two is a choice between two values
#: and reads fine on a line; three is where the line stops being one.
_LADDER = 3


def _ladder_arms(node: Node) -> int:
    """How many choices this returned expression makes, wherever they sit.

    Counted over the whole subtree rather than down the else side alone,
    because the compiler nests them either way. `Holes.WellOpal_cost` is
    `A ? (B ? 6 : C ? 60 : X) : Y` -- two arms on the else side, so an else-side
    count says "leave it", and the ladder it is hiding renders as 190
    characters on one line. Three choices is three choices whichever arm they
    are written into.
    """
    arms = 0
    pending = [node]
    while pending:
        current = pending.pop()
        if current.type == "ternary_expression":
            arms += 1
        pending.extend(current.named_children)
    return arms


def _writes_nothing(rendered: str) -> bool:
    """Whether a rendered statement is `X = X`, which writes nothing.

    One line, because it is asked in two places -- a sequence used as a value
    and the prefix lifted out of `return (a, b, c)` -- and two spellings of "is
    this a no-op" is one more than the number that can be right.
    """
    assignment = split_assignment(rendered)
    return assignment is not None and assignment[0] == assignment[1]
