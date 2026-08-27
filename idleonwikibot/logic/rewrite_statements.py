"""Render a statement node, and turn the compiler's expressions back into one.

Half of this module is ordinary printing -- an `if` is an `if`, a `for` is a
`for`. The other half is the interesting part: the compiler writes control flow
as expressions, so a `&&` in statement position is a guarded block and a `?:` in
statement position is an if/else, and only the tree says which of those a given
node is (decision 51). :meth:`Statements._statement` is where that is decided,
and it is why these handlers cannot be done over rendered text.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.logic.rewrite_base import NodeRenderer, _indent, _unwrap


class Statements(NodeRenderer):
    """How each kind of statement node is printed."""

    def _n_statement_block(self, node: Node) -> str:
        parts = [self._node(child) for child in node.named_children]
        return "\n".join(p for p in parts if p)

    def _n_if_statement(self, node: Node) -> str:
        condition = self._field(node, "condition")
        consequence = self._field(node, "consequence")
        alternative = self._field(node, "alternative")
        prefix, head = self._condition(condition)
        body = _indent(self._node(consequence)) if consequence is not None else ""
        out = f"if {head}:\n{body}"
        if alternative is not None:
            inner = alternative.named_children[0] if alternative.named_children else None
            rendered = self._node(inner) if inner is not None else ""
            if inner is not None and inner.type == "if_statement" and rendered.startswith("if "):
                # `else if` reads better flattened -- but only when the inner `if`
                # renders as a bare `if`. A hoisted condition (below) prepends
                # statement lines, and `el` + those lines would be nonsense; nest
                # such a branch under `else` instead.
                out += "\nel" + rendered
            elif inner is not None:
                out += "\nelse:\n" + _indent(rendered)
        return prefix + out if prefix else out

    def _condition(self, node: Node | None) -> tuple[str, str]:
        """A condition, with any comma-operator assignments lifted out ahead of it.

        The compiler writes `if ((e = save.DNSM, !has(e))):` -- an assignment and
        a test welded together with the comma operator. The assignment is a
        statement that happens before the test, not part of it, so it is hoisted
        to its own line; only the last element of the sequence is the real
        condition. Returns ``(prefix_lines, head)``, the prefix ending in a newline
        so callers can prepend it, or empty when there is nothing to lift.
        """
        if node is None:
            return "", "?"
        inner = node
        while inner.type == "parenthesized_expression" and inner.named_children:
            inner = inner.named_children[0]
        if inner.type != "sequence_expression":
            return "", self._node(node)
        *lifted, test = inner.named_children
        prefix = "".join(
            f"{rendered}\n"
            for rendered in (self._statement(c) for c in lifted)
            if rendered
        )
        return prefix, self._node(test)

    def _n_for_statement(self, node: Node) -> str:
        """A C-style ``for``, with its initialiser lifted above the loop.

        ``for (init; cond; step) body`` is ``init; while (cond) { body; step }``
        -- the initialiser runs exactly once, before the first test -- so
        hoisting it out is meaning-preserving whatever it holds. The compiler
        writes several initialisers welded together with the comma operator, and
        flattening those into the header produced a `for (` whose head ran to
        three lines and whose condition was not on the first of them.

        It also stopped anything downstream from reading the loop. The peephole
        parses the rewriter's text back by indentation, so a header spanning
        three lines came out as two loose statements and a block whose header
        was the tail of the real one -- and the adjacent-collapse pass then
        folded the counter's ``s = 0`` into that tail, turning ``s < t`` into
        ``0 < t``: a condition that never changes, printed as though it were the
        game's. That was live on the corpus until this.

        The *increment* clause stays in the header. It runs once per iteration,
        and hoisting it would be the change of meaning this is careful not to
        make. Measured on 1.20a: 179 of the 280 ``for`` statements carry a comma
        initialiser and **none of the 280 carries an increment at all** -- the
        compiler folds the step into the body -- so nothing in this corpus tests
        that branch and it is written to be right rather than to be exercised.
        """
        hoisted = self._for_initialiser(node)
        parts = []
        for label in ("condition", "increment"):
            child = self._field(node, label)
            if child is not None:
                rendered = self._node(child).strip().rstrip(";")
                if rendered:
                    parts.append(rendered)
        body = self._field(node, "body")
        rendered_body = _indent(self._node(body)) if body is not None else ""
        return f"{hoisted}for ({'; '.join(parts)}):\n{rendered_body}"

    def _for_initialiser(self, node: Node) -> str:
        """The loop's initialisers as their own lines, ending in a newline."""
        child = self._field(node, "initializer")
        if child is None:
            return ""
        rendered = self._node(child).strip().rstrip(";").strip()
        if not rendered:
            return ""
        return rendered + "\n"

    def _n_while_statement(self, node: Node) -> str:
        condition = self._field(node, "condition")
        body = self._field(node, "body")
        prefix, head = self._condition(condition)
        rendered = _indent(self._node(body)) if body is not None else ""
        return f"{prefix}while {head}:\n{rendered}"

    def _n_variable_declaration(self, node: Node) -> str:
        return self._declarations(node)

    def _n_lexical_declaration(self, node: Node) -> str:
        return self._declarations(node)

    def _declarations(self, node: Node) -> str:
        out = []
        for declarator in node.named_children:
            if declarator.type != "variable_declarator":
                continue
            name = self._field(declarator, "name")
            value = self._field(declarator, "value")
            if name is None:
                continue
            # Its value has been substituted at every use, so the line is dead.
            if self.text(name) in self._inlined:
                continue
            if value is None:
                out.append(f"{self._node(name)} = undefined")
            else:
                out.append(f"{self._node(name)} = {self._node(value)}")
        return "\n".join(out)

    def _n_empty_statement(self, node: Node) -> str:
        return ""

    def _n_break_statement(self, node: Node) -> str:
        return "break"

    def _n_continue_statement(self, node: Node) -> str:
        return "continue"

    def _n_expression_statement(self, node: Node) -> str:
        return self._statement(node.named_children[0])

    def _n_sequence_expression(self, node: Node) -> str:
        # The comma operator in statement position is just several statements run
        # in turn, so each element is rendered as a statement -- which is what lets
        # a short-circuit buried in a comma list still become an `if`.
        #
        # Empties are dropped rather than joined. An element that only writes a
        # name already substituted away renders as nothing, and joining nothing
        # leaves a blank line -- or, where the whole sequence is an operand of
        # an `or`, a line ending on a bare `or` with its right side on the next.
        return "\n".join(
            rendered
            for rendered in (self._statement(c) for c in node.named_children)
            if rendered
        )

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
        if node.type == "sequence_expression":
            return "\n".join(
                rendered
                for rendered in (self._statement(c) for c in node.named_children)
                if rendered
            )
        if self._is_dead_assignment(node):
            return ""
        if node.type == "binary_expression":
            op = self._field(node, "operator")
            left = self._field(node, "left")
            right = self._field(node, "right")
            if (
                op is not None
                and left is not None
                and right is not None
                and self.text(op) == "&&"
            ):
                return f"if {self._node(left)}:\n{_indent(self._block_body(right))}"
        if node.type == "ternary_expression":
            rendered = self._ternary_statement(node)
            if rendered is not None:
                return rendered
        return self._node(node)

    def _is_dead_assignment(self, node: Node) -> bool:
        """Whether this statement only writes a name already substituted away."""
        if node.type != "assignment_expression":
            return False
        left = self._field(node, "left")
        return (
            left is not None
            and left.type == "identifier"
            and self.text(left) in self._inlined
        )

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

    def _n_return_statement(self, node: Node) -> str:
        if not node.named_children:
            return "return"
        child = node.named_children[0]
        # `return (a, b, c)` runs a and b for their effects and returns c. The
        # comma operator is the compiler welding statements onto the returned
        # value; splitting them back out is the same lift as a sequence condition.
        if child.type == "sequence_expression":
            *lifted, last = child.named_children
            prefix = "".join(
                f"{rendered}\n"
                for rendered in (self._statement(c) for c in lifted)
                if rendered
            )
            return f"{prefix}return {self._node(last)}"
        return f"return {self._node(child)}"
