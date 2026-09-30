"""The shared machinery every node renderer needs.

:class:`NodeRenderer` holds what the rewrite is carrying while it walks a tree --
the bundle bytes, the name overrides, and the three sets recording what was
found -- plus the dispatch that turns a node into text. The handlers themselves
live in the sibling modules and are mixed into one class by
:mod:`logic.rewrite`; this is what they all stand on, and it is a separate module
so that neither of them has to import the other to reach it.

The module-level tables and text helpers are here for the same reason: the
operator flip is used while rendering an expression and the indent while
rendering a statement, and a shared leaf module is the only place both can read
them from without a cycle.
"""

from __future__ import annotations

from collections.abc import Callable
from decimal import Decimal, InvalidOperation

from tree_sitter import Node

from idleonwikibot.core.logic.engine_names import SCRIPT, EngineClasses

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
#: `getValueForScene` is **not** here, and that is the point: it takes two
#: arguments -- the attribute and a key within it -- where these take one.
#: Read as one of them it dropped the key and prefixed the attribute twice,
#: so `getValueForScene(save.SceneEvents_n, "_DefaultExpType")` printed as
#: `save.save.SceneEvents_n`: a name that does not exist, and the only
#: string the whole corpus lost. One rule, `ArbitraryCode.LevelReqPortals`.
STATE_ACCESSORS = frozenset({"getGameAttribute", "getReserved"})

#: Game attributes that hold data the game *ships* rather than the player's own
#: progress. Everything else read through `getGameAttribute` is save state.
DATA_CONTAINERS = frozenset({"CustomLists", "CustomMaps"})

#: Game attributes that are the developer's scratch cache of calculated values
#: rather than anything the player has. `DNSM` expands to
#: `DummyNumbersStatManager` and the game reads it under both names.
CACHE_CONTAINERS = frozenset({"DNSM", "DummyNumbersStatManager"})

#: What the cache is called on the page, whichever name the game reached for.
#: **One thing gets one name.** Four rules read it both ways within themselves
#: -- `DungeonStat.HP` sets `cache.DummyNumbersStatManager.PlayerHPmaxDN` and
#: adds `cache.DNSM.DungeonStats.maxHp` two lines later -- and a reader has no
#: way to know those are the same container.
CACHE_NAME = "DNSM"

#: JavaScript's own machinery, showing through as though it were a game rule.
#: `f.call(this, x)` is how JavaScript invokes a function, and `Object.keys` is
#: how it lists an object's keys; neither is a piece of Idleon. They were being
#: recorded in `calls` and printed in the Uses line of 74 rules.
ENGINE_CALLS = frozenset({"call", "keys"})

#: Marks a read of the player's save file. Worth the noise: `Spelunk[46]` looks
#: exactly like a table lookup, and a reader who goes hunting for what entry 46
#: of Spelunk means will not find one -- nothing in the shipped data says, because
#: it is a slot in a save file. It also separates two names that genuinely
#: collide: `Research` is both a shipped table and the player's research levels.
STATE_PREFIX = "save."

#: Marks a read of the developer's cache. A third category, and it earns its own
#: mark for the same reason `save.` does: unprefixed, `DNSM` reads like a shipped
#: table and sends a reader hunting for data that does not exist; prefixed
#: `save.`, it claims to be the player's own progress, which it is not.
CACHE_PREFIX = "cache."

#: Comparisons an `.indexOf` sentinel test can be spelled with. Both orientations
#: are here because the compiler writes either -- `0 <= x.indexOf(y)` is the same
#: question as `x.indexOf(y) >= 0`, and the de-yoda flip that would make them
#: look alike happens on text, too late for this. Which sentinel and which
#: direction still decide whether there is a short reading at all:
#: `indexOf(y) > 0` is "found, but not first", and has none.
INDEX_TESTS = frozenset({"==", "!=", ">=", "<", "<=", ">"})

#: The longest name the minifier gives a temporary. Anything longer was written
#: by a person and means something.
MAX_TEMPORARY_NAME = 2

#: Read more often than this and the name is load-bearing rather than noise.
MAX_READS = 4

#: A substituted value longer than this makes the formula harder to read, which
#: is the opposite of what inlining is for.
MAX_INLINED = 60


class NodeRenderer:
    """What a rewrite carries while it walks a tree, and how it dispatches.

    Args:
        source: The bundle bytes the nodes came from.
        rename: Optional map applied to recognised call names, e.g. turning
            ``GetTalentNumber`` into ``Talent``.
        names: Readable names for the game's own identifiers, from overrides.
        inline: Whether to substitute the minifier's temporaries away.
        engine: The bundle's own registry of minified class names, so a leaked
            receiver can be printed as what it is. Resolved per site, never by
            the letter -- see :mod:`logic.engine_names`.
    """

    def __init__(
        self,
        source: bytes,
        rename: dict[str, str] | None = None,
        names: dict[str, str] | None = None,
        inline: bool = True,
        engine: EngineClasses | None = None,
    ) -> None:
        self.source = source
        #: What the bundle calls each of its own minified classes. Empty when a
        #: caller has no tree to read it off, in which case every receiver is
        #: printed as the compiler left it -- the same output as before this
        #: existed.
        self.engine = engine if engine is not None else EngineClasses()
        self.rename = rename or {}
        #: Readable names for the game's own identifiers, from overrides.
        self.names = names or {}
        self.inline = inline
        self.calls: set[str] = set()
        self.state: set[str] = set()
        self.unknown: set[str] = set()
        self._inlined: dict[str, str] = {}
        #: The rule's own inputs, minified name to the name to print. Set per
        #: rule by :meth:`Rewriter.rewrite`, because a name belongs to one rule
        #: -- `t` is the atom in one branch and something else in the next.
        self.inputs: dict[str, str] = {}
        #: Assignments a statement has already printed on a line of its own,
        #: by their span in the bundle, to the target each now prints as. See
        #: :meth:`Statements._lift_first`.
        self._lifted: dict[tuple[int, int], str] = {}
        #: Functions passed to a call being printed as a block under it, by
        #: span. Each prints as nothing inside the call's own argument list.
        self._block_arguments: set[tuple[int, int]] = set()
        #: The node being rewritten, which bounds a scope walk.
        self._root: Node | None = None

    def text(self, node: Node) -> str:
        return self.source[node.start_byte : node.end_byte].decode("utf-8", "replace")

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

    def _target(self, node: Node) -> str:
        """Render a node standing where a *place* is written, not a value.

        Declared here rather than only on the expression mixin because both
        halves of the renderer need it: an assignment used as a receiver is
        rewritten in statement position and has to name the place it binds.
        The expression mixin overrides it with the substitution rules; this is
        the plain rendering it falls back to.
        """
        return self._node(node)

    def _assignment_text(self, node: Node) -> str:
        """`a = b = v` as one chain, however deep the compiler nested it."""
        left = self._field(node, "left")
        right = self._field(node, "right")
        if left is None or right is None:
            return " ".join(self.text(node).split())
        inner = _unwrap(right)
        if inner.type == "assignment_expression" and _span(inner) not in self._lifted:
            return f"{self._target(left)} = {self._assignment_text(inner)}"
        return f"{self._target(left)} = {self._node(right)}"

    def _substituted(self, node: Node) -> str | None:
        """What an identifier prints as where its temporary was substituted away.

        None where it was not, or where a function inside the rewritten body
        declares the letter as its own parameter: `function(e) {...}` inside a
        body that set `var e = this` reads the timer event, not the behaviour.
        """
        name = self.text(node)
        if name not in self._inlined or self._shadowed(node, name):
            return None
        return self._inlined[name]

    def _scope_of(self, node: Node, name: str) -> Node | None:
        """The function whose parameter this name is here, or None for the body's own."""
        current = node.parent
        while current is not None and current != self._root:
            if current.type in ("function_expression", "arrow_function"):
                parameters = current.child_by_field_name("parameters")
                if parameters is not None and any(
                    self.text(one) == name for one in parameters.named_children
                ):
                    return current
                single = current.child_by_field_name("parameter")
                if single is not None and self.text(single) == name:
                    return current
            current = current.parent
        return None

    def _shadowed(self, node: Node, name: str) -> bool:
        """Whether a function between this node and the rewritten root declares the name."""
        return self._scope_of(node, name) is not None

    def _engine_class(self, node: Node | None) -> str | None:
        """The fully qualified engine class this receiver is, or None."""
        if node is None:
            return None
        return self.engine.of(node, self.source)

    def _receiver(self, node: Node | None) -> str | None:
        """How to print an engine receiver: its real name, or nothing at all.

        Returns the short class name, or the empty string for Stencyl's own
        script helper, whose members are the game's scripting verbs and whose
        receiver carries nothing -- ``c.randomInt(1, 6)`` is ``randomInt(1, 6)``.
        None when this is not an engine class here.
        """
        found = self._engine_class(node)
        if found is None:
            return None
        return "" if found == SCRIPT else found.rsplit(".", 1)[-1]

def _unwrap(node: Node) -> Node:
    """Strip redundant parentheses to reach the expression inside them."""
    while node.type == "parenthesized_expression" and len(node.named_children) == 1:
        node = node.named_children[0]
    return node


def _is_empty_string(node: Node) -> bool:
    """Whether a node is the empty string literal the compiler coerces with."""
    return node.type == "string" and node.end_byte - node.start_byte == 2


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
     "&&", "||", "and", "or", "in", "not", "if", "then", "else",
     # An assignment is never a whole value on its own: bracketed, it reads as
     # one; bare, `A and x = v` reads as a comparison followed by a write.
     "=", "+=", "-=", "*=", "/="}
)

#: How a comparison flips when its literal operand is moved to the right. `a < b`
#: and `b > a` are the same claim; the `<=`/`>=` pair is where a hurried swap goes
#: wrong, which is why every entry here is pinned by a boundary test.
FLIPPED = {"<": ">", ">": "<", "<=": ">=", ">=": "<=", "==": "==", "!=": "!="}

#: JavaScript's boolean operators, written as the words the pages use.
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

    **Written out exactly.** The expansion is taken with :class:`~decimal.Decimal`
    rather than with `f"{value:f}"`, which stops at six decimal places and
    silently rounds anything finer. `FarmingStuffs.NextCropChanceDENOM` tests
    `6942e-8` and the page said `t == 0.000069`: not a tidier spelling of the
    same constant but **a different comparison**, and one a reader checking the
    threshold against the game would have got wrong. Exact beats short here --
    a constant is the one thing on the page that has to be itself.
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
    try:
        Decimal(text)
    except InvalidOperation:
        return text
    if value.is_integer() and abs(value) < 1e16:
        return str(int(value))
    # Plain decimal rather than an exponent, and every digit the literal has.
    # Trailing zeros go only from a fraction: `3e21` expands to a 22-digit
    # integer, and stripping its zeros would leave `3`.
    rendered = format(Decimal(text), "f")
    if "." in rendered:
        rendered = rendered.rstrip("0").rstrip(".")
    return rendered or text


def _span(node: Node) -> tuple[int, int]:
    """Where a node is in the bundle, which is what identifies it across passes."""
    return (node.start_byte, node.end_byte)
