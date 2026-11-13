"""The tree a rule's changed fragment parses into, and putting a tree back into text."""

from __future__ import annotations

import re
from dataclasses import dataclass

#: Arithmetic the game does to a bonus, as opposed to a bonus it looks up. These
#: have their arguments read as expressions; everything else that is called is a
#: reference, and its arguments are the game's business rather than this
#: project's.
ARITHMETIC = frozenset(
    {"max", "min", "floor", "round", "pow", "abs", "ceil", "sqrt", "len", "str"}
)

#: The rewritten output's own words. None of them is a name, and `primary`
#: accepted any identifier-shaped token as one -- so a fragment that is just
#: `and`, or `return`, parsed as a reference to something called `and` and was
#: then reported as a term. The same class of error as `* (1 +)`, one grammar up.
KEYWORDS = frozenset(
    {"if", "elif", "else", "then", "and", "or", "not", "in", "for", "while",
     "return", "do"}
)

#: Where a conditional's test ends and its value begins. The renderer writes
#: ``then`` for an inline conditional and ``:`` for a statement one.
THEN = ("then", ":")

#: Comparisons a condition is built from. Kept apart from the arithmetic: a
#: comparison is never a term, so reaching one outside a condition is how this
#: knows a fragment is a slice through the middle of a test.
COMPARISONS = frozenset({"==", "!=", "<", ">", "<=", ">="})

#: How the leading operator reads when the term is otherwise plain.
JOINS = {
    "+": "additive",
    "-": "subtracted",
    "*": "multiplicative",
    "/": "as a divisor",
}


#: Spaces the tokeniser opened up inside the game's own text. `+{% Crystal Mob
#: Spawn Chance` comes back as `+ { % Crystal ...` and `PIT O' PAGES` as
#: `PIT O ' PAGES`; closing those is tidying the presentation, which is allowed,
#: and is the only thing done to the game's own words. The apostrophe closes on
#: its left only -- `PIT O' PAGES` has a space after it and the game put it
#: there. A multiplier's `X` closes on its number: `1.20X CLASS EXP`.
_LOOSE = re.compile(r"(?<=[{}]) | (?=[{}%])|(?<=\w) (?=')|(?<=\d) (?=X\b)")


def tidy_spaces(text: str) -> str:
    return _LOOSE.sub("", text.strip())


@dataclass(frozen=True, slots=True)
class Node:
    """Base for the little expression tree a fragment parses into."""


@dataclass(frozen=True, slots=True)
class Number(Node):
    text: str


@dataclass(frozen=True, slots=True)
class Literal(Node):
    """A quoted string standing on its own.

    Its own node rather than a `Number`, so a coefficient shape can never read
    a string as a per-unit count, and not a `Reference`, so a bare string is
    never named as though it were one of the game's bonuses.
    """

    text: str


@dataclass(frozen=True, slots=True)
class Reference(Node):
    """A call into the game's own data, or a read of a saved value.

    ``args`` is kept as the text between the brackets rather than parsed. What
    is in there is the game's own indexing, sometimes with the annotator's
    resolution written into it, and re-deriving either would be inventing.
    """

    name: str
    args: str
    #: Trailing subscripts, e.g. the ``[4][10]`` of ``save.Spelunk[4][10]``.
    subscript: str = ""

    @property
    def annotation(self) -> tuple[str, str] | None:
        """The index and what the annotator resolved it to, if it did."""
        head, sign, tail = self.args.partition(" = ")
        if not sign:
            return None
        return head.strip(), tidy_spaces(tail)

    def describe(self) -> str:
        """The reference as a reader should see it, with nothing left out."""
        resolved = self.annotation
        if resolved is None:
            call = f"{self.name}({self.args})" if self.args or "(" in self.name else self.name
            return call + self.subscript
        index, meaning = resolved
        return f"{self.name} {index} ({meaning}){self.subscript}"


@dataclass(frozen=True, slots=True)
class Call(Node):
    name: str
    args: tuple[Node, ...]


@dataclass(frozen=True, slots=True)
class Binary(Node):
    operator: str
    left: Node
    right: Node


@dataclass(frozen=True, slots=True)
class Negated(Node):
    inner: Node


@dataclass(frozen=True, slots=True)
class Branch(Node):
    """One clause of a conditional: a test, and what it evaluates to.

    ``condition`` is the build's own text rather than a tree. It is shown and
    never taken apart -- what makes a branch readable is *which* test it is,
    and re-deriving `t >= 70` from a parse would say nothing the tokens do not.
    A bare ``else`` clause has no condition.
    """

    condition: str
    body: Node


class NotAFragment(ValueError):
    """The fragment is not a whole expression, so it gets no reading."""


def references(node: Node) -> list[Reference]:
    """Every reference in a parsed fragment, in the order it is written.

    A bare arithmetic name is not one. `floor` on its own is a call the term
    matcher cut the brackets off, and counting it as a read would put `floor`
    in a list of the game's data.
    """
    if isinstance(node, Reference):
        return [] if node.name in ARITHMETIC and not node.args else [node]
    if isinstance(node, Binary):
        return references(node.left) + references(node.right)
    if isinstance(node, Negated):
        return references(node.inner)
    if isinstance(node, Call):
        return [ref for arg in node.args for ref in references(arg)]
    if isinstance(node, Branch):
        return references(node.body)
    return []


def _children(node: Node) -> tuple[Node, ...]:
    """The parts of a node, for walking down to a single reference."""
    if isinstance(node, Binary):
        return (node.left, node.right)
    if isinstance(node, Negated):
        return (node.inner,)
    if isinstance(node, Call):
        return node.args
    if isinstance(node, Branch):
        return (node.body,)
    return ()


def contexts(node: Node) -> list[tuple[Reference, Node]]:
    """Each read in a body, with the most of the maths that is only about it.

    The largest subtree still holding exactly that one reference. On
    `round(max(0.6, 1 - StampBonus("GoldBallz") / 100) * (20 + (10 *
    save.ArcadeUpg[t] + pow(save.ArcadeUpg[t], 1.92))))` that is
    `max(0.6, 1 - StampBonus("GoldBallz") / 100)`, `10 * save.ArcadeUpg[t]` and
    `pow(save.ArcadeUpg[t], 1.92)` -- one line each, which is the bar, and every
    character of it the build's own.
    """
    found = references(node)
    if len(found) == 1:
        return [(found[0], node)]
    return [pair for child in _children(node) for pair in contexts(child)]


#: How tightly each operator binds, for putting a parsed node back into text.
PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2}


def render(node: Node) -> str:
    """A parsed node back as text, bracketed only where it has to be.

    Used to write one term of a split fragment on its own line. The tokens are
    the build's own; what this decides is where the brackets go, and it puts
    back exactly the ones precedence needs -- so `* (1 + X / 100)` keeps its
    pair and `+ Companions(171)` gains none.
    """
    if isinstance(node, (Number, Literal)):
        return node.text
    if isinstance(node, Reference):
        call = f"{node.name}({node.args})" if node.args or "(" in node.name else node.name
        return call + node.subscript
    if isinstance(node, Call):
        return f"{node.name}({', '.join(render(arg) for arg in node.args)})"
    if isinstance(node, Negated):
        return "-" + bracketed(node.inner, max(PRECEDENCE.values()) + 1)
    if isinstance(node, Binary):
        rank = PRECEDENCE[node.operator]
        left = bracketed(node.left, rank)
        # The right of a `-` or a `/` needs brackets at its own level too:
        # `a - (b - c)` is not `a - b - c`.
        return f"{left} {node.operator} {bracketed(node.right, rank + 1)}"
    raise NotAFragment(f"nothing to render: {node!r}")


def bracketed(node: Node, rank: int) -> str:
    text = render(node)
    if isinstance(node, Binary) and PRECEDENCE[node.operator] < rank:
        return f"({text})"
    return text
