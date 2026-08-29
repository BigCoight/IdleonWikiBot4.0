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

from idleonwikibot.core.logic.blocks import _assignment
from idleonwikibot.core.logic.blocks import negated as _negated
from idleonwikibot.core.logic.rewrite_base import NodeRenderer, _indent, _unwrap

#: How many arms a returned ternary ladder needs before it is written as
#: if/elif instead of shown as one value. Two is a choice between two values
#: and reads fine on a line; three is where the line stops being one.
_LADDER = 3


#: What a step does to the counter it steps. Which side the operator sits on
#: decides the *expression's* value and not the effect, and only the effect
#: survives when the step is a statement of its own.
_STEPS = {"++": "+", "--": "-"}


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
        """The loop's initialisers as their own lines, ending in a newline.

        Asks :meth:`_statement` for them, because that is what they are: the
        compiler welds several with the comma operator and each runs once,
        before the loop. This was the only caller that reached
        `_n_sequence_expression` from statement position, and it is the reason
        that handler used to join with newlines -- which then put a newline
        inside the brackets of every *condition* holding a comma list. Each
        position now asks for what it means, and neither has to guess.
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
                self._node(child)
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
        # The path with the binding still in it, so the tail can be taken off
        # it rather than rebuilt from source -- the source carries the engine's
        # `.h` and its casts, and this is the rendered spelling.
        rendered = self._node(left)
        prefix = f"{bound} = {container}"
        if not rendered.startswith(prefix):
            return None
        tail = rendered[len(prefix) :]
        return (
            f"{bound} = {container}\n"
            f"{container}{tail} = {self._node(right)}"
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
            # `a || b` in statement position is the same guard negated: the game
            # runs the right side only when the left is *false*. Decision 51 took
            # `&&` and left this, so `cache.DNSM.TotKngdSt is set or (e = ..., ...)`
            # printed as a line ending on a bare `or` with its block below it --
            # four rules on 1.20b, and the memoisation guard is exactly the shape
            # a reader most needs to see as a guard.
            if (
                op is not None
                and left is not None
                and right is not None
                and self.text(op) == "||"
            ):
                return (
                    f"if {_negated(self._node(left))}:"
                    f"\n{_indent(self._block_body(right))}"
                )
        if node.type == "ternary_expression":
            rendered = self._ternary_statement(node)
            if rendered is not None:
                return rendered
        stepped = self._counter_step(node)
        if stepped is not None:
            return stepped
        return self._node(node)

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
            return self._returned(child)
        if child.type == "ternary_expression" and self._unfolds(child):
            return self._returned_branches(child)
        return f"return {self._node(child)}"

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

def _writes_nothing(rendered: str) -> bool:
    """Whether a rendered statement is `X = X`, which writes nothing.

    One line, because it is asked in two places -- a sequence used as a value
    and the prefix lifted out of `return (a, b, c)` -- and two spellings of "is
    this a no-op" is one more than the number that can be right.
    """
    assignment = _assignment(rendered)
    return assignment is not None and assignment[0] == assignment[1]
