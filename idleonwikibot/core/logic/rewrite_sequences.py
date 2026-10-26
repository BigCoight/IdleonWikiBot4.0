"""Render a node in statement position: the compiler's `&&`, `||`, `?:` and comma lists turned back into guards, branches and statements.

Handlers are found by name (``_n_<node type>``), so this module and :mod:`~logic.rewrite_statements` share one renderer.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.logic.blocks import negated as _negated
from idleonwikibot.core.logic.rewrite_base import _indent, _span, _unwrap
from idleonwikibot.core.logic.rewrite_effects import _STEPS, _plain_place
from idleonwikibot.core.logic.rewrite_returns import Returns, _writes_nothing


class Sequences(Returns):
    """How expressions standing as statements are printed."""

    def _n_expression_statement(self, node: Node) -> str:
        return self._statement(node.named_children[0])

    def _n_sequence_expression(self, node: Node) -> str:
        # **This is the value position.** A comma list standing as a statement
        # never arrives here: `_statement` matches `sequence_expression` itself
        # and renders each element on its own line, which is what lets a
        # short-circuit buried in a comma list become an `if`. Everything that
        # reaches *this* handler came through `_node`, where the comma list is
        # a value -- one value, being the last element, with the ones before it
        # evaluated for their effects.
        #
        # It rendered them as statements anyway, joined by newlines, and so put
        # a newline inside the brackets of whatever was asking for the value:
        #
        #     for (i < round(SushiStuff("MaxTier", 0, 0) + 1) and (n = i++
        #     save.Sushi[5][n] >= 0)):
        #
        # Neither line's brackets balance, so neither is anything a reader can
        # follow -- and the peephole parses this text back by indentation, so
        # neither is anything a later pass can read either. 17 rules were cut
        # in half this way. Joined with commas, as the game wrote it.
        #
        # Empties are dropped rather than joined. An element that only writes a
        # name already substituted away renders as nothing, and joining nothing
        # leaves a blank line -- or, where the whole sequence is an operand of
        # an `or`, a line ending on a bare `or` with its right side on the next.
        #
        # `X = X` goes with them, and it is the same thing one step later: the
        # de-aliaser substitutes a container into the very line that named it,
        # so `e = cache.DNSM` becomes `cache.DNSM = cache.DNSM`. Reading a path
        # and writing it straight back is not a write. `simplify._drop_self_assign`
        # catches these in statement position; **a sequence used as a *value*
        # never reaches it**, and 12 rules on 1.20b opened with
        # `then (cache.DNSM = cache.DNSM` -- one of them corrupting the whole
        # `else` branch of `CauldronStats.ResearchSpeed`.
        # Rendered with `_node` and not `_statement`, for the same reason the
        # join is a comma: an element of a value is a value. `_statement` turns
        # a `&&` into an `if` block, and comma-joining a block put a header and
        # a body on the same line inside the brackets of the condition asking
        # for the value -- `and (if cache.DNSM.NjaDN22 == -1 ...:` in
        # `Ninja.GenerateItem`. The two filters `_statement` applied are kept:
        # an assignment nothing reads is still dropped, and so is a write that
        # writes what was already there.
        return ", ".join(
            rendered
            for rendered in (
                self._element(child)
                for child in node.named_children
                if not self._is_dead_assignment(child)
            )
            if rendered and not _writes_nothing(rendered)
        )

    def _receiver_binding(self, node: Node) -> str | None:
        """`(e = D).h.X = v` as the two statements it is.

        The compiler parks a container in a temporary *while* writing through
        it. Rendered as one line it came out `e = cache.DNSM.X = v`, which
        reads as a chain -- and the peephole then split that chain the way
        chains split, into `e = v` and `cache.DNSM.X = v`. So the page carried
        a write to `e` that never happens, and once the de-aliaser resolved the
        temporary it read `cache.DNSM = v`: a claim that the whole cache had
        been replaced by one value. 12 rules said it.

        What the game does is bind the temporary and write through the
        container: `e = cache.DNSM` and `cache.DNSM.X = v`. The de-aliaser then
        substitutes the temporary and drops the dead binding, which is how
        every other alias in this corpus is already handled.
        """
        if node.type != "assignment_expression":
            return None
        left = self._field(node, "left")
        right = self._field(node, "right")
        if left is None or right is None:
            return None
        inner = _receiver_assignment(left)
        if inner is None:
            return None
        target = self._field(inner, "left")
        value = self._field(inner, "right")
        if target is None or value is None:
            return None
        bound, container = self._target(target), self._node(value)
        # The binding prints as the container it binds, so the path is the
        # container's own spelling -- the source carries the engine's `.h` and
        # its casts, and this is the rendered one.
        self._lifted[_span(inner)] = container
        write = f"{self._node(left)} = {self._node(right)}"
        if self._idle_engine_binding(inner):
            return write
        return f"{bound} = {container}\n{write}"

    def _statement(self, node: Node) -> str:
        """Render a node that stands in statement position.

        This is where an expression the compiler used for control flow is turned
        back into control flow. A `&&` statement is a guarded block -- the game
        runs the right side only when the left is true -- so it becomes an `if`. A
        `?:` in statement position is an if/else the compiler wrote as an
        expression, so it becomes one, chaining to `elif` when its else-branch is
        another `?:`. A comma list is several statements, each handled here in
        turn. Inside a condition none of this applies: there `a && b` is still
        `a and b` and `x ? y : z` is still `if x then y else z`, because the value
        is what the condition is testing.
        """
        if node.type == "parenthesized_expression" and len(node.named_children) == 1:
            return self._statement(node.named_children[0])
        bound = self._receiver_binding(node)
        if bound is not None:
            return bound
        if node.type == "sequence_expression":
            return "\n".join(
                rendered
                for rendered in (self._statement(c) for c in node.named_children)
                if rendered
            )
        if self._is_dead_assignment(node):
            return ""
        if node.type == "binary_expression":
            guarded = self._guard_statement(node)
            if guarded is not None:
                return guarded
        if node.type == "ternary_expression":
            lifted = self._lift_first(self._field(node, "condition"))
            rendered = self._ternary_statement(node)
            if rendered is not None:
                return lifted + rendered
        stepped = self._counter_step(node)
        if stepped is not None:
            return stepped
        blocks = self._call_with_blocks(node)
        if blocks is not None:
            return blocks
        if node.type == "assignment_expression":
            return self._assignment_statement(node)
        if node.type == "augmented_assignment_expression":
            return self._augmented_text(node)
        return self._lift_first(node) + self._node(node)

    def _guard_statement(self, node: Node) -> str | None:
        """A `&&` or `||` in statement position as the guarded block it is, or None."""
        op = self._field(node, "operator")
        left = self._field(node, "left")
        right = self._field(node, "right")
        if (
            op is not None
            and left is not None
            and right is not None
            and self.text(op) == "&&"
        ):
            folded = self._dead_guard(left)
            if folded is not None:
                return folded
            lifted = self._lift_first(left)
            return (
                f"{lifted}if {self._node(left)}:"
                f"\n{_indent(self._block_body(right))}"
            )
        # `a || b` in statement position is the same guard negated: the game
        # runs the right side only when the left is *false*. Handling `&&`
        # and not this prints `cache.DNSM.TotKngdSt is set or (e = ..., ...)`
        # as a line ending on a bare `or` with its block below it -- four
        # rules on 1.20b, and a memoisation guard is exactly the shape a
        # reader most needs to see as a guard.
        if (
            op is not None
            and left is not None
            and right is not None
            and self.text(op) == "||"
        ):
            lifted = self._lift_first(left)
            return (
                f"{lifted}if {_negated(self._node(left))}:"
                f"\n{_indent(self._block_body(right))}"
            )
        return None

    def _assignment_statement(self, node: Node) -> str:
        """An assignment chain in statement position, what its value assigns on the way lifted."""
        # From the value the whole chain stores: `a = b = v` is one
        # statement, and only what `v` assigns on the way is lifted.
        value, places = node, []
        while value.type == "assignment_expression":
            places.append(self._field(value, "left"))
            right = self._field(value, "right")
            if right is None:
                break
            value = _unwrap(right)
        plain = all(place is not None and _plain_place(place) for place in places)
        lifted = self._lift_first(value) if plain else ""
        if plain and len(places) > 1 and value.type == "update_expression":
            # `this._DN5 = i = t++` steps `t` once: the innermost place
            # takes the step and each outer one copies the place inside it,
            # so the counted-loop pass sees `i = t++` as the loop's own.
            shown = [self._target(place) for place in places if place is not None]
            copies = [
                f"{outer} = {inner}"
                for outer, inner in reversed(list(zip(shown, shown[1:], strict=False)))
            ]
            return "\n".join([f"{lifted}{shown[-1]} = {self._node(value)}", *copies])
        return lifted + self._assignment_text(node)

    def _counter_step(self, node: Node) -> str | None:
        """``e++`` standing alone, as the ``e += 1`` the page's language spells.

        Only in statement position, and that is the whole of why it is safe:
        which side the operator sits on decides what the *expression* is worth,
        and a statement's value goes nowhere. Inside an expression the two are a
        step apart -- ``s = e++`` and ``s = ++e`` differ by one -- so those keep
        the compiler's spelling and are still counted as residue.

        17 rules carried a bare step; 11 of them had nothing else in the way,
        and neither a reader nor anything reading the page back had a `++` in
        its vocabulary.
        """
        if node.type != "update_expression":
            return None
        target = self._field(node, "argument")
        if target is None:
            return None
        for child in node.children:
            step = _STEPS.get(self.text(child))
            if step is not None:
                return f"{self._target(target)} {step}= 1"
        return None

    def _is_dead_assignment(self, node: Node) -> bool:
        """Whether this statement only writes a name already substituted away."""
        if node.type != "assignment_expression":
            return False
        left = self._field(node, "left")
        if left is None or left.type != "identifier":
            return False
        return self._substituted(left) is not None or self._idle_engine_binding(node)

    def _ternary_statement(self, node: Node) -> str | None:
        condition = self._field(node, "condition")
        consequence = self._field(node, "consequence")
        alternative = self._field(node, "alternative")
        if condition is None or consequence is None or alternative is None:
            return None
        out = f"if {self._node(condition)}:\n{_indent(self._block_body(consequence))}"
        inner = _unwrap(alternative)
        if inner.type == "ternary_expression":
            # `x ? a : y ? b : c` is an if/elif chain; flatten it as one.
            out += "\nel" + self._statement(inner)
        else:
            out += f"\nelse:\n{_indent(self._block_body(alternative))}"
        return out

    def _block_body(self, node: Node) -> str:
        """Render a node as a block body, without the parentheses it came in.

        The guarded side of a `&&` or `?:` statement is a parenthesized sequence --
        the parentheses group it for the compiler and mean nothing once it is an
        indented block, so they are dropped. Routed through `_statement` so a
        short-circuit or ternary nested in the body becomes control flow too.
        """
        return self._statement(_unwrap(node))


def _receiver_assignment(node: Node) -> Node | None:
    """The assignment a place is written *through*, if there is one.

    Walks down the object side of `(e = D).h.X[0]` to whatever the path starts
    at, and answers only when that is a bracketed assignment.
    """
    current = node
    while current.type in ("member_expression", "subscript_expression"):
        objected = current.child_by_field_name("object")
        if objected is None:
            return None
        current = objected
    if current.type != "parenthesized_expression" or len(current.named_children) != 1:
        return None
    inner = current.named_children[0]
    return inner if inner.type == "assignment_expression" else None
