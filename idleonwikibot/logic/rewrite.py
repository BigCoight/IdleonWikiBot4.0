"""Render the game's compiled logic as something a person can read.

The game's formulas survive minification as expressions like::

    return(5*m._customBlock_Summoning("EventShopOwned",42,0)+(1+k._customBlock_
    GetTalentNumber(1,26)/100)*(1+(c.asNumber(a.engine.getGameAttribute("DNSM")
    .h.BoxRewards.h.CrystalSpawn)+p._customBlock_Shrine(6))/100)*...

Most of that is engine plumbing rather than game rules. Stripping it leaves the
formula the wiki actually documents::

    5 * Summoning("EventShopOwned", 42, 0)
      + (1 + Talent(1, 26) / 100)
      * (1 + (BoxRewards.CrystalSpawn + Shrine(6)) / 100)
      * ...

This module walks the parse tree and prints it back with the plumbing removed.
It is deliberately a *rewriter*, not an evaluator: it never guesses at a value,
and anything it does not recognise is printed as it was rather than dropped, so
the output is always a faithful account of the original.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from tree_sitter import Node

#: Wrappers the compiler inserts that carry no game meaning.
TRANSPARENT_CALLS = frozenset(
    {
        "asNumber",
        "asInt",
        "string",
        "parseNum",
        "toString",
        "asBool",
    }
)

#: `Math.foo(...)` reads better unqualified.
MATH_FUNCTIONS = frozenset(
    {"max", "min", "floor", "ceil", "round", "abs", "pow", "sqrt", "log", "random"}
)

#: Engine accessors whose only argument is the name of the thing being read.
STATE_ACCESSORS = frozenset({"getGameAttribute", "getReserved", "getValueForScene"})

#: Game attributes that hold data the game *ships* rather than the player's own
#: progress. Everything else read through `getGameAttribute` is save state.
DATA_CONTAINERS = frozenset({"CustomLists", "CustomMaps"})

#: Marks a read of the player's save file. Worth the noise: `Spelunk[46]` looks
#: exactly like a table lookup, and a reader who goes hunting for what entry 46
#: of Spelunk means will not find one -- nothing in the shipped data says, because
#: it is a slot in a save file. It also separates two names that genuinely
#: collide: `Research` is both a shipped table and the player's research levels.
STATE_PREFIX = "save."

#: The longest name the minifier gives a temporary. Anything longer was written
#: by a person and means something.
MAX_TEMPORARY_NAME = 2

#: Read more often than this and the name is load-bearing rather than noise.
MAX_READS = 4

#: A substituted value longer than this makes the formula harder to read, which
#: is the opposite of what inlining is for.
MAX_INLINED = 60


@dataclass
class Rewritten:
    """A rewritten expression, plus what it referenced."""

    #: The rewritten expression itself.
    text: str
    #: Rules this one reaches, as ``Function("Key")``. What makes the cross-links
    #: between markdown pages possible.
    calls: set[str] = field(default_factory=set)
    #: Reads of the player's save file, without the ``save.`` prefix. Kept apart
    #: from :attr:`calls` because a save slot has no shipped table behind it, and
    #: annotating one with a table's meaning is the bug the prefix exists to stop.
    state: set[str] = field(default_factory=set)
    #: Names the rewriter could not account for. Reported, never guessed at.
    unknown: set[str] = field(default_factory=set)


@dataclass
class _Uses:
    """How often each name in one subtree is written and read.

    Kept apart from the decision that reads it, because "written more than once?"
    is a question about the parse tree and "worth inlining?" is a question about
    readability, and they were being answered in one pass.
    """

    #: Writes per name. `i++` counts as two, which is what stops a loop counter
    #: being replaced by its initial value -- pinned by a test.
    writes: dict[str, int] = field(default_factory=dict)
    #: The value of each name's *first* write. A second write disqualifies the
    #: name, so nothing later would have a use for its value.
    values: dict[str, Node] = field(default_factory=dict)
    #: Reads per name, counted from every identifier in the subtree.
    reads: dict[str, int] = field(default_factory=dict)


class Rewriter:
    """Prints a parse tree back as readable pseudo-code.

    Args:
        source: The bundle bytes the nodes came from.
        rename: Optional map applied to recognised call names, e.g. turning
            ``GetTalentNumber`` into ``Talent``.
    """

    def __init__(
        self,
        source: bytes,
        rename: dict[str, str] | None = None,
        names: dict[str, str] | None = None,
        inline: bool = True,
    ) -> None:
        self.source = source
        self.rename = rename or {}
        #: Readable names for the game's own identifiers, from overrides.
        self.names = names or {}
        self.inline = inline
        self.calls: set[str] = set()
        self.state: set[str] = set()
        self.unknown: set[str] = set()
        self._inlined: dict[str, str] = {}

    # ------------------------------------------------------------------

    def text(self, node: Node) -> str:
        return self.source[node.start_byte : node.end_byte].decode("utf-8", "replace")

    def rewrite(self, node: Node) -> Rewritten:
        """Rewrite one expression or statement."""
        self.calls, self.state, self.unknown = set(), set(), set()
        self._inlined = self._collect_inlinable(node) if self.inline else {}
        body = self._node(node)
        return Rewritten(body, set(self.calls), set(self.state), set(self.unknown))

    def _collect_inlinable(self, root: Node) -> dict[str, str]:
        """Temporaries worth substituting away.

        The minifier turns `DNSM.BoxRewards.Spawn` into `t = DNSM.BoxRewards`
        followed by `t.Spawn`, which reads as noise. A name assigned exactly once,
        read a few times, and holding a short expression is inlined so the formula
        shows what it is really made of.

        Every threshold here is a guard against inlining something that is not a
        minifier temporary. A long name was written by a person; a name read many
        times is load-bearing; a long value makes the formula worse, not better.
        """
        uses = self._uses(root)
        out: dict[str, str] = {}
        for variable, count in uses.writes.items():
            if count != 1 or len(variable) > MAX_TEMPORARY_NAME:
                continue
            if uses.reads.get(variable, 0) > MAX_READS:
                continue
            rendered = self._node(uses.values[variable])
            if len(rendered) <= MAX_INLINED and "\n" not in rendered:
                out[variable] = rendered
        return out

    def _uses(self, root: Node) -> _Uses:
        """How often each name in the subtree is written and read.

        Written *more than once* is the question this exists to answer, and it is
        the one the four node types below disagree about: a declarator and a plain
        assignment each carry the value they store, while `i++` and `x += 1` carry
        none and are counted as two writes so that a loop counter can never be
        mistaken for a temporary. Reads are counted from every identifier,
        including the ones inside those writes -- deliberately, since over-counting
        can only make this decline to inline.
        """
        uses = _Uses()
        stack = [root]
        while stack:
            node = stack.pop()
            if node.type == "variable_declarator":
                self._record_write(
                    uses,
                    node.child_by_field_name("name"),
                    node.child_by_field_name("value"),
                )
            elif node.type == "assignment_expression":
                self._record_write(
                    uses,
                    node.child_by_field_name("left"),
                    node.child_by_field_name("right"),
                )
            elif node.type in ("update_expression", "augmented_assignment_expression"):
                for child in node.named_children:
                    if child.type == "identifier":
                        uses.writes[self.text(child)] = (
                            uses.writes.get(self.text(child), 0) + 2
                        )
            elif node.type == "identifier":
                uses.reads[self.text(node)] = uses.reads.get(self.text(node), 0) + 1
            stack.extend(node.children)
        return uses

    def _record_write(self, uses: _Uses, name: Node | None, value: Node | None) -> None:
        """One name given one value. Only the first value is kept.

        A second write disqualifies the name anyway, so there is nothing for a
        later value to be used for.
        """
        if name is None or value is None or name.type != "identifier":
            return
        variable = self.text(name)
        uses.writes[variable] = uses.writes.get(variable, 0) + 1
        uses.values.setdefault(variable, value)

    # ------------------------------------------------------------------

    def _node(self, node: Node) -> str:
        handler: Callable[[Node], str] | None = getattr(
            self, f"_n_{node.type}", None
        )
        if handler is None:
            self.unknown.add(node.type)
            return " ".join(self.text(node).split())
        return handler(node)

    def _field(self, node: Node, name: str) -> Node | None:
        return node.child_by_field_name(name)

    # -- literals ------------------------------------------------------

    def _n_number(self, node: Node) -> str:
        return plain_number(self.text(node))

    def _n_string(self, node: Node) -> str:
        return self.text(node)

    def _n_identifier(self, node: Node) -> str:
        name = self.text(node)
        if name in self._inlined:
            return self._inlined[name]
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
        parts = []
        for label in ("initializer", "condition", "increment"):
            child = self._field(node, label)
            if child is not None:
                rendered = self._node(child).strip().rstrip(";")
                if rendered:
                    parts.append(rendered)
        body = self._field(node, "body")
        rendered_body = _indent(self._node(body)) if body is not None else ""
        return f"for ({'; '.join(parts)}):\n{rendered_body}"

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

    def _n_empty_statement(self, node: Node) -> str:
        return ""

    def _n_break_statement(self, node: Node) -> str:
        return "break"

    def _n_continue_statement(self, node: Node) -> str:
        return "continue"

    def _n_expression_statement(self, node: Node) -> str:
        return self._statement(node.named_children[0])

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
            return "\n".join(self._statement(child) for child in node.named_children)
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

    def _ternary_statement(self, node: Node) -> str | None:
        condition = self._field(node, "condition")
        consequence = self._field(node, "consequence")
        alternative = self._field(node, "alternative")
        if condition is None or consequence is None or alternative is None:
            return None
        out = f"if {self._node(condition)}:\n{_indent(self._block_body(consequence))}"
        inner = alternative
        while inner.type == "parenthesized_expression" and len(inner.named_children) == 1:
            inner = inner.named_children[0]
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
        inner = node
        while inner.type == "parenthesized_expression" and len(inner.named_children) == 1:
            inner = inner.named_children[0]
        return self._statement(inner)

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

        # `-1 != x.indexOf(y)` is a membership test the compiler spelled with an
        # index. `y in x` is what it means, and reads as what a person would ask.
        if operator in ("==", "!="):
            membership = self._membership(left, right, operator)
            if membership is not None:
                return membership

        # De-yoda: a literal on the left of a comparison reads backwards -- `9 > i`
        # is the game asking `i < 9`. The operator flips with the operands so the
        # claim is unchanged; the `<=`/`>=` swaps are the ones easy to get wrong
        # under a hurried edit, so they are pinned by tests.
        if operator in FLIPPED and _is_num_literal(left) and not _is_num_literal(right):
            return f"{self._node(right)} {FLIPPED[operator]} {self._node(left)}"

        return f"{self._node(left)} {WORD_OPERATORS.get(operator, operator)} {self._node(right)}"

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

    def _n_sequence_expression(self, node: Node) -> str:
        # The comma operator in statement position is just several statements run
        # in turn, so each element is rendered as a statement -- which is what lets
        # a short-circuit buried in a comma list still become an `if`.
        return "\n".join(self._statement(child) for child in node.named_children)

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

        self.calls.add(name)
        return f"{self._node(callee)}({', '.join(args)})"

    def _callee_name(self, callee: Node) -> str:
        if callee.type == "member_expression":
            prop = self._field(callee, "property")
            return self.text(prop) if prop is not None else ""
        if callee.type == "identifier":
            return self.text(callee)
        return ""


def _is_atomic(text: str) -> bool:
    """Whether a rendered expression needs no parentheses around it.

    True for a literal, a name, a member chain or a single call -- anything with
    no operator at the top level of nesting.
    """
    depth = 0
    for token in text.split(" "):
        depth += token.count("(") + token.count("[")
        depth -= token.count(")") + token.count("]")
        if depth == 0 and token in _OPERATORS:
            return False
    return True


_OPERATORS = frozenset(
    {"+", "-", "*", "/", "%", "==", "!=", "<", ">", "<=", ">=",
     "&&", "||", "and", "or", "in", "not", "if", "then", "else"}
)

#: How a comparison flips when its literal operand is moved to the right. `a < b`
#: and `b > a` are the same claim; the `<=`/`>=` pair is where a hurried swap goes
#: wrong, which is why every entry here is pinned by a boundary test.
FLIPPED = {"<": ">", ">": "<", "<=": ">=", ">=": "<=", "==": "==", "!=": "!="}

#: JavaScript's boolean operators, written the way decision 39 asks for.
WORD_OPERATORS = {"&&": "and", "||": "or"}


def _is_num_literal(node: Node) -> bool:
    """Whether a node is a number, counting a signed one like `-1` or `+2`.

    The de-yoda flip keys on a literal sitting on the left of a comparison, and
    the compiler writes its sentinels as `-1`, which parses as a unary minus over
    a number rather than as a number node.
    """
    if node.type == "number":
        return True
    if node.type == "unary_expression":
        arg = node.child_by_field_name("argument")
        return arg is not None and arg.type == "number"
    return False


def _indent(text: str, by: str = "    ") -> str:
    """Indent a block, leaving blank lines alone."""
    return "\n".join(by + line if line else line for line in text.split("\n"))


def plain_number(text: str) -> str:
    """Write a number the way a reader expects, not the way a compiler emitted it.

    The bundle is full of `2e3` and `86e3`. Those are exact integers, and the
    wiki documents them as 2000 and 86000.

    Minifiers also drop the leading zero of a fraction, so the same constant is
    written `0.37` in one build and `.37` in the next. Restoring it is worth more
    than tidiness: without it every rule holding a fraction reads as changed when
    two differently-formatted bundles are compared.
    """
    if text.lower().startswith("0x"):
        return text
    if text.startswith("."):
        text = "0" + text
    elif text.startswith("-."):
        text = "-0" + text[1:]
    if "e" not in text.lower():
        return text
    try:
        value = float(text)
    except ValueError:
        return text
    if value.is_integer() and abs(value) < 1e16:
        return str(int(value))
    # Keep small fractions readable rather than turning 1e-05 into 0.00001.
    rendered = f"{value:f}".rstrip("0").rstrip(".")
    return rendered or text
