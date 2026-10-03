"""Statements the compiler folded into expressions, printed as statements.

The minifier writes `if (A) { s1; s2; if (B) body }` as one condition, an
assignment inside the comparison that reads it, and a callback inline in the
call it is handed to. Printed where they stand these gave lines that are not
valid -- `if null == r = temp = e = 0:` -- and two thirds of the handlers that
read the game's tables carried one. This is where each is taken back out: a
statement to its own line, a callback to a block under its call, and an
assignment that cannot move to its own brackets.

Split from :mod:`logic.rewrite_statements`, which renders what the bundle wrote
as a statement; these render what it wrote as a value and meant as one.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator

from tree_sitter import Node

from idleonwikibot.core.logic.blocks import _split_top
from idleonwikibot.core.logic.rewrite_base import NodeRenderer, _indent, _span, _unwrap


class Effects(NodeRenderer):
    """Where a statement written as a value is printed as the statement it is."""

    def _statement(self, node: Node) -> str:
        """A node in statement position; :class:`Statements` is what prints one.

        Declared here because an effect taken out of a value is printed as a
        statement, and the statement renderer is the mixin built on this one.
        """
        raise NotImplementedError

    def _unfolded_if(self, operands: list[Node], body: str) -> str | None:
        """`if (A && (s1, s2, B)) body` as the nested `if`s it was written as.

        The compiler folds `if (A) { s1; s2; if (B) body }` into one condition
        and only where the `if` has no `else`: 132 of them in the handlers
        that read the game's tables, none with one. Printed as one condition
        it put statements inside a test. None when no operand carries
        statements, so the ordinary rendering stands.
        """
        at = next(
            (
                index
                for index, operand in enumerate(operands)
                if _unwrap(operand).type == "sequence_expression"
            ),
            None,
        )
        if at is None:
            return None
        *effects, test = _unwrap(operands[at]).named_children
        rest = [*_and_operands(test), *operands[at + 1 :]]
        inner = self._unfolded_if(rest, body)
        if inner is None:
            # A lone leading comma list whose test folds nothing is the
            # ordinary lifted condition, which `_condition` already prints.
            if at == 0 and len(operands) == 1:
                return None
            inner = f"if {self._joined(rest)}:\n{body}"
        lines = [
            rendered
            for rendered in (self._statement(one) for one in effects)
            if rendered
        ]
        lines.append(inner)
        joined = "\n".join(lines)
        if at == 0:
            return joined
        return f"if {self._joined(operands[:at])}:\n{_indent(joined)}"

    def _joined(self, operands: list[Node]) -> str:
        """Operands of an `and` chain as one test, bracketed where they bind looser."""
        return " and ".join(_and_operand(self._node(one)) for one in operands)

    def _lift_first(self, node: Node | None) -> str:
        """Assignments this expression makes before anything else, as statements.

        `if (108 + (s = e++) <= 109 || ...)` sets `s` before it reads anything
        that could see it: the `108` in front of it is a number. So the
        assignment is a statement ahead of the test, and the test reads `s`.
        Returns the lines ending in a newline, or empty. The lifted node is
        remembered, and prints as its target where the expression is rendered.
        An assignment anywhere else keeps its place, in brackets.
        """
        out = ""
        while node is not None:
            found = _first_assignment(node)
            if found is None or _span(found) in self._lifted:
                return out
            left = self._field(found, "left")
            right = self._field(found, "right")
            if left is None or right is None:
                return out
            target = self._target(left)
            out += "".join(f"{line}\n" for line in self._assignment_lines(target, right))
            self._lifted[_span(found)] = target
        return out

    def _assignment_lines(self, target: str, right: Node) -> list[str]:
        """`target = right` as the statements it makes, a step apart from its value."""
        inner = _unwrap(right)
        if inner.type == "update_expression":
            argument = self._field(inner, "argument")
            operator = next(
                (self.text(one) for one in inner.children if self.text(one) in _STEPS),
                None,
            )
            if argument is not None and operator is not None:
                counter = self._target(argument)
                step = f"{counter} {_STEPS[operator]}= 1"
                prefix = self.text(inner).startswith(operator)
                read = f"{target} = {counter}"
                return [step, read] if prefix else [read, step]
        if inner.type == "assignment_expression":
            return [f"{target} = {self._assignment_text(inner)}"]
        return [f"{target} = {self._node(right)}"]

    def _dead_guard(self, test: Node) -> str | None:
        """`null == (r = _ = e = 0) && ...` as the assignment alone.

        Haxe's default-argument idiom: assign, and fill in a default if what
        was assigned is null. A number is never null, so the guard never runs
        and the statement is the assignment. `ArbitraryCode.AddChatMessage`
        printed `if null == r = temp = e = 0:` for it six times.
        """
        inner = _unwrap(test)
        if inner.type != "binary_expression":
            return None
        operator = self._field(inner, "operator")
        if operator is None or self.text(operator) not in ("==", "==="):
            return None
        sides = [self._field(inner, "left"), self._field(inner, "right")]
        if not any(side is not None and side.type in ("null", "undefined") for side in sides):
            return None
        for side in sides:
            if side is None:
                continue
            assigned = _unwrap(side)
            if assigned.type != "assignment_expression":
                continue
            value = assigned
            while value.type == "assignment_expression":
                right = self._field(value, "right")
                if right is None:
                    return None
                value = _unwrap(right)
            if value.type in ("number", "string", "true", "false"):
                return self._assignment_text(assigned)
        return None

    def _call_with_blocks(self, node: Node) -> str | None:
        """A call handed a function, with the function as a block beneath it.

        `runLater(700, function(e){...}, this.actor)` is
        `runLater(700, this.actor):` with the body indented under it. The call
        keeps the game's own name, so one form serves `runLater`,
        `runPeriodically` and the tween listeners alike; printed inline the
        body was the compiler's JavaScript, unread. None when no argument is a
        function.
        """
        if node.type != "call_expression":
            return None
        arguments = self._field(node, "arguments")
        if arguments is None:
            return None
        functions = [
            one
            for one in arguments.named_children
            if _unwrap(one).type in _FUNCTIONS or _captured(one) is not None
        ]
        if not functions:
            return None
        spans = {_span(one) for one in functions}
        self._block_arguments |= spans
        header = self._node(node)
        self._block_arguments -= spans
        header = (
            header.replace(f", {_HOLE}", "").replace(f"{_HOLE}, ", "").replace(_HOLE, "")
        )
        out = []
        for one in functions:
            function = _unwrap(one)
            bound = ""
            captured = _captured(one)
            if captured is not None:
                # Haxe's loop capture: the outer function is called at once
                # with the loop's values, and returns the callback. The
                # callback runs later, with those values as they were then.
                outer, function = captured
                names = _parameters(_unwrap(self._field(outer, "function") or outer), self.text)
                values = self._field(outer, "arguments")
                shown = [self._node(v) for v in values.named_children] if values else []
                pairs = [f"{name} = {value}" for name, value in zip(names, shown, strict=False)]
                bound = f" with {', '.join(pairs)}" if pairs else ""
            body = self._field(function, "body")
            if body is None:
                continue
            rendered = (
                self._node(body)
                if body.type == "statement_block"
                else f"return {self._node(body)}"
            )
            given = [
                name
                for name in _parameters(function, self.text)
                if _reads(body, name, self.text)
            ]
            suffix = bound + (f" given {', '.join(given)}" if given else "")
            out.append(f"{header}{suffix}:\n{_indent(rendered or 'pass')}")
        return "\n".join(out)

    def _idle_engine_binding(self, node: Node) -> bool:
        """`e = Engine.engine` where nothing reads `e` as anything but the engine.

        A game attribute prints as `save.X` whichever receiver reached it, so
        a binding of the engine says nothing unless the letter is read some
        other way before it is written again. `_event_KILL` binds it 37 times.
        A loop round the binding counts every read inside it, since those can
        run after it.
        """
        if node.type == "assignment_expression":
            place, value = self._field(node, "left"), self._field(node, "right")
        elif node.type == "variable_declarator":
            place, value = self._field(node, "name"), self._field(node, "value")
        else:
            return False
        if place is None or value is None or place.type != "identifier":
            return False
        value = _unwrap(value)
        prop = self._field(value, "property") if value.type == "member_expression" else None
        if prop is None or self.text(prop) != "engine" or self._root is None:
            return False
        name = self.text(place)
        end = min(
            (
                one.start_byte
                for one in _walk(self._root)
                if one.start_byte > node.end_byte and _writes_name(one, name, self.text)
            ),
            default=self._root.end_byte,
        )
        loop = _enclosing_loop(node, self._root)
        writes = (
            [
                one.start_byte
                for one in _walk(loop)
                if _writes_name(one, name, self.text) and one.start_byte != node.start_byte
            ]
            if loop is not None
            else []
        )
        scope = self._scope_of(place, name)
        for one in _walk(self._root):
            if one.type != "identifier" or one == place or self.text(one) != name:
                continue
            if _engine_member(one, self.text) or self._scope_of(one, name) != scope:
                continue
            if node.end_byte <= one.start_byte < end:
                return False
            # Earlier in the same loop, the binding reaches a read on the next
            # pass unless the letter is written again before that read.
            if (
                loop is not None
                and loop.start_byte <= one.start_byte < node.start_byte
                and not any(loop.start_byte <= at < one.start_byte for at in writes)
            ):
                return False
        return True

    def _augmented_text(self, node: Node) -> str:
        """`x += v` in statement position, where its value goes nowhere."""
        left = self._field(node, "left")
        right = self._field(node, "right")
        operator = self._field(node, "operator")
        if left is None or right is None or operator is None:
            return " ".join(self.text(node).split())
        return f"{self._node(left)} {self.text(operator)} {self._node(right)}"

    def _element(self, node: Node) -> str:
        """One element of a comma list used as a value.

        An assignment here is set off by the commas either side of it, so it
        takes no brackets of its own: `(n = i++, save.Sushi[5][n] >= 0)`.
        """
        inner = _unwrap(node)
        if inner.type == "assignment_expression":
            return self._assignment_text(inner)
        if inner.type == "augmented_assignment_expression":
            return self._augmented_text(inner)
        return self._node(node)


#: What a step does to the counter it steps. Which side the operator sits on
#: decides the *expression's* value and not the effect, and only the effect
#: survives when the step is a statement of its own.
_STEPS = {"++": "+", "--": "-"}


def _and_operands(node: Node) -> list[Node]:
    """The operands of an `&&` chain, in the order they are tested."""
    inner = _unwrap(node)
    if inner.type == "binary_expression":
        operator = inner.child_by_field_name("operator")
        left = inner.child_by_field_name("left")
        right = inner.child_by_field_name("right")
        if (
            operator is not None
            and operator.text == b"&&"
            and left is not None
            and right is not None
        ):
            return [*_and_operands(left), *_and_operands(right)]
    return [node]


def _and_operand(rendered: str) -> str:
    """One operand of an `and`, bracketed where it binds looser than `and`."""
    looser = (
        len(_split_top(rendered, " or ")) > 1
        or rendered.startswith("if ")
        or len(_split_top(rendered, ", ")) > 1
    )
    return f"({rendered})" if looser else rendered


def _first_assignment(node: Node) -> Node | None:
    """The assignment this expression makes before it reads anything, if any.

    Walks the operand evaluated first: the left of an operator, the test of a
    conditional, the object of a member. Past a left operand only where that
    operand is a literal, which reads nothing an assignment could change.
    """
    current = _unwrap(node)
    while True:
        kind = current.type
        if kind == "assignment_expression":
            return current
        if kind == "binary_expression":
            left = current.child_by_field_name("left")
            right = current.child_by_field_name("right")
            operator = current.child_by_field_name("operator")
            if left is None or right is None or operator is None:
                return None
            short = operator.text in (b"&&", b"||", b"??")
            left_found = _first_assignment(left)
            if left_found is not None or short or _unwrap(left).type not in _LITERALS:
                return left_found
            current = _unwrap(right)
            continue
        field = _EVALUATED_FIRST.get(kind)
        if field is None:
            return None
        child = current.child_by_field_name(field)
        if child is None:
            return None
        current = _unwrap(child)


def _plain_place(node: Node) -> bool:
    """Whether writing this place evaluates nothing that could act: no call in it."""
    stack = [node]
    while stack:
        current = stack.pop()
        if current.type in ("call_expression", "assignment_expression", "update_expression"):
            return False
        stack.extend(current.children)
    return True


def _parameters(function: Node, text: Callable[[Node], str]) -> list[str]:
    """A function's parameter names, in order."""
    parameters = function.child_by_field_name("parameters")
    if parameters is None:
        single = function.child_by_field_name("parameter")
        return [text(single)] if single is not None else []
    return [text(one) for one in parameters.named_children if one.type == "identifier"]


def _reads(body: Node, name: str, text: Callable[[Node], str]) -> bool:
    """Whether this body mentions the name at all."""
    stack = [body]
    while stack:
        current = stack.pop()
        if current.type == "identifier" and text(current) == name:
            return True
        stack.extend(current.children)
    return False


#: What a function is in the bundle: `function (e) { ... }` or `(e) => ...`.
_FUNCTIONS = frozenset({"function_expression", "arrow_function", "function"})


#: Where a function handed to a call stood in the call's own argument list.
_HOLE = "\x00"


#: The operand each kind of expression evaluates before any other.
_EVALUATED_FIRST = {
    "ternary_expression": "condition",
    "member_expression": "object",
    "subscript_expression": "object",
    "unary_expression": "argument",
}


#: What reads nothing when evaluated.
_LITERALS = frozenset({"number", "string", "true", "false", "null"})


def _captured(node: Node) -> tuple[Node, Node] | None:
    """`(function(e){ return function(n){...} })(r)` as the call and the callback.

    None for anything else. The outer function must do nothing but return the
    inner one, so printing the inner one's body with the outer's bindings is
    the whole of what runs.
    """
    call = _unwrap(node)
    if call.type != "call_expression":
        return None
    outer = call.child_by_field_name("function")
    if outer is None or _unwrap(outer).type not in _FUNCTIONS:
        return None
    body = _unwrap(outer).child_by_field_name("body")
    if body is None or body.type != "statement_block" or body.named_child_count != 1:
        return None
    returned = body.named_children[0]
    if returned.type != "return_statement" or returned.named_child_count != 1:
        return None
    inner = _unwrap(returned.named_children[0])
    return (call, inner) if inner.type in _FUNCTIONS else None


#: Members of the engine a game attribute is reached through.
_ENGINE_MEMBERS = frozenset({"gameAttributes", "getGameAttribute"})

#: The statements whose body runs more than once.
_LOOPS = frozenset({"for_statement", "for_in_statement", "while_statement", "do_statement"})


def _walk(node: Node) -> Iterator[Node]:
    stack = [node]
    while stack:
        current = stack.pop()
        yield current
        stack.extend(current.children)


def _writes_name(node: Node, name: str, text: Callable[[Node], str]) -> bool:
    """Whether this node assigns the bare name."""
    if node.type == "assignment_expression":
        left = node.child_by_field_name("left")
    elif node.type == "variable_declarator":
        left = node.child_by_field_name("name")
    else:
        return False
    return left is not None and left.type == "identifier" and text(left) == name


def _engine_member(node: Node, text: Callable[[Node], str]) -> bool:
    """Whether this identifier is read only to reach the engine's attributes."""
    parent = node.parent
    if parent is None or parent.type != "member_expression":
        return False
    if parent.child_by_field_name("object") != node:
        return False
    prop = parent.child_by_field_name("property")
    return prop is not None and text(prop) in _ENGINE_MEMBERS


def _enclosing_loop(node: Node, root: Node) -> Node | None:
    current = node.parent
    while current is not None and current != root:
        if current.type in _LOOPS:
            return current
        current = current.parent
    return None
