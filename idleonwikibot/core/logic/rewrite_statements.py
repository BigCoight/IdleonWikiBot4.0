"""Render a statement node, and turn the compiler's expressions back into one.

Half of this module is ordinary printing -- an `if` is an `if`, a `for` is a
`for`. The other half is the interesting part: the compiler writes control flow
as expressions, so a `&&` in statement position is a guarded block and a `?:` in
statement position is an if/else, and only the tree says which of those a given
node is. :meth:`Statements._statement` is where that is decided, and it is why
these handlers cannot be done over rendered text.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.logic.rewrite_base import _indent, _span, _unwrap
from idleonwikibot.core.logic.rewrite_effects import (
    _and_operands,
)
from idleonwikibot.core.logic.rewrite_sequences import Sequences


class Statements(Sequences):
    """How each kind of statement node is printed."""

    def _n_statement_block(self, node: Node) -> str:
        parts = [self._node(child) for child in node.named_children]
        return "\n".join(p for p in parts if p)

    def _n_if_statement(self, node: Node) -> str:
        condition = self._field(node, "condition")
        consequence = self._field(node, "consequence")
        alternative = self._field(node, "alternative")
        body = _indent(self._node(consequence)) if consequence is not None else ""
        if alternative is None and condition is not None:
            unfolded = self._unfolded_if(_and_operands(condition), body)
            if unfolded is not None:
                return unfolded
        lifted = self._lift_first(condition)
        prefix, head = self._condition(condition)
        prefix = lifted + prefix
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
        """The loop's initialisers as their own lines, ending in a newline.

        Asks :meth:`_statement` for them, because that is what they are: the
        compiler welds several with the comma operator and each runs once,
        before the loop. This is the only caller that reaches
        `_n_sequence_expression` from statement position, so having that handler
        join with newlines instead puts a newline inside the brackets of every
        *condition* holding a comma list. Each position asks for what it means,
        and neither has to guess.
        """
        child = self._field(node, "initializer")
        if child is None:
            return ""
        rendered = self._statement(child).strip().rstrip(";").strip()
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
            if self._substituted(name) is not None or self._idle_engine_binding(declarator):
                continue
            if value is None:
                # `var s;` assigns nothing: the compiler hoists the name, and a
                # `var` inside a loop does not clear it on the next pass.
                # `s = undefined` said it did.
                if node.type == "lexical_declaration":
                    out.append(f"{self._node(name)} = undefined")
                continue
            inner = _unwrap(value)
            stored = inner
            while stored.type == "assignment_expression":
                right = self._field(stored, "right")
                if right is None:
                    break
                stored = _unwrap(right)
            # From what the chain stores, as for a statement: `var s = X.P = 0`
            # lifted `X.P = 0` and left `s = X.P`, which reads as an alias of
            # the field where the game copies a number.
            lifted = self._lift_first(stored) if stored is not inner else self._lift_first(value)
            shown = (
                self._assignment_text(inner)
                if inner.type == "assignment_expression"
                and _span(inner) not in self._lifted
                else self._node(value)
            )
            out.append(f"{lifted}{self._node(name)} = {shown}")
        return "\n".join(out)

    def _n_empty_statement(self, node: Node) -> str:
        return ""

    def _n_break_statement(self, node: Node) -> str:
        return "break"

    def _n_continue_statement(self, node: Node) -> str:
        return "continue"


