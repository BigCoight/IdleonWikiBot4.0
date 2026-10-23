"""Say what a changed fragment of a rule does, in a sentence.

The logic diff already knows more than it prints. A fragment like
``+ (Companions(171 = Armadillo) + CardBonus(14 = +{% Crystal Mob Spawn Chance))``
carries three separate things: the leading operator says how the term joins the
sum, the calls say which of the game's bonuses it is, and the annotator has
already resolved what the numbers mean. Printed raw, a reader has to take all
three apart again. This module puts them together.

**It turns structure it already has into a sentence. It does not re-read the
game.** Every name in a reading is the call's own name, spelled as the bundle
spells it, so a reader can find it in the rule page and in the bundle. Nothing
here invents an English word for a call.

**Nothing is dropped, ever.** The fragment is parsed whole: if a single token
of it is not accounted for, there is no reading and the caller keeps the raw
form. That is the point of parsing rather than pattern-matching on text -- a
sentence that quietly covers half an expression is worse than the expression,
because it reads as complete. The maths is printed under the sentence in any
case, so the reading is a way in rather than a replacement.

Only shapes with a settled meaning get a reading. ``* (1 + X / 100)`` is the
game's percentage-bonus idiom and is named as one; a fragment whose shape is
not on that list keeps its raw form even when it parses, and the number of
those is reported.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from idleonwikibot.core.logic.tokens import SIGNS_A_NUMBER, _render, _tokens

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
        return head.strip(), _tidy(tail)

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


#: Spaces the tokeniser opened up inside the game's own text. `+{% Crystal Mob
#: Spawn Chance` comes back as `+ { % Crystal ...` and `PIT O' PAGES` as
#: `PIT O ' PAGES`; closing those is tidying the presentation, which is allowed,
#: and is the only thing done to the game's own words. The apostrophe closes on
#: its left only -- `PIT O' PAGES` has a space after it and the game put it
#: there. A multiplier's `X` closes on its number: `1.20X CLASS EXP`.
_LOOSE = re.compile(r"(?<=[{}]) | (?=[{}%])|(?<=\w) (?=')|(?<=\d) (?=X\b)")


def _tidy(text: str) -> str:
    return _LOOSE.sub("", text.strip())


class _Parser:
    """A recursive-descent pass over one fragment's tokens.

    Small on purpose. It recognises arithmetic, calls and **one conditional
    clause** -- no statements, no assignment, no chain of them -- because a
    fragment holding one of those is not a term and has no reading to give.

    The conditional came late and deliberately narrow. Measured over the 48
    adjacent pairs in the archive, **70** balanced fragments hold one of the
    rewriter's own words; **13** of those are a whole clause and 52 are a slice
    through the middle of one (`if X then` with nothing after it, `then 0.25
    else 1`). Bracket balance passes all 70, which is why it cannot be the only
    test: a fragment holding a word is a term only when it parses as a clause.
    """

    def __init__(self, tokens: list[str]) -> None:
        self.tokens = tokens
        self.at = 0

    def peek(self) -> str | None:
        return self.tokens[self.at] if self.at < len(self.tokens) else None

    def take(self) -> str:
        token = self.tokens[self.at]
        self.at += 1
        return token

    def expect(self, token: str) -> None:
        if self.peek() != token:
            raise NotAFragment(f"expected {token!r}, found {self.peek()!r}")
        self.at += 1

    def clause(self) -> Node:
        """One clause of a conditional -- ``if``, ``elif``, or a bare ``else``.

        A trailing ``else`` or ``elif`` is consumed and dropped rather than
        parsed into the node. The clause a term edit reports is the one that
        arrived; what the rule falls back to is the rest of the rule, which the
        fragment does not hold and so cannot honestly claim.
        """
        head = self.take()
        if head == "else" and self.peek() not in ("if", "elif"):
            return Branch("", self.expression())
        if head == "else":
            head = self.take()
        start = self.at
        self.condition()
        condition = _render(self.tokens[start : self.at])
        if self.peek() not in THEN:
            raise NotAFragment(f"a branch with no body: {self.peek()!r}")
        self.take()
        node = Branch(condition, self.expression())
        if self.peek() in ("elif", "else"):
            self.clause()
        return node

    def condition(self) -> Node:
        node = self.conjunction()
        while self.peek() == "or":
            self.take()
            node = Binary("or", node, self.conjunction())
        return node

    def conjunction(self) -> Node:
        node = self.comparison()
        while self.peek() == "and":
            self.take()
            node = Binary("and", node, self.comparison())
        return node

    def comparison(self) -> Node:
        left = self.expression()
        if self.peek() in COMPARISONS:
            return Binary(self.take(), left, self.expression())
        return left

    def expression(self) -> Node:
        node = self.term()
        while self.peek() in ("+", "-"):
            node = Binary(self.take(), node, self.term())
        return node

    def term(self) -> Node:
        node = self.unary()
        while self.peek() in ("*", "/"):
            node = Binary(self.take(), node, self.unary())
        return node

    def unary(self) -> Node:
        if self.peek() == "-":
            self.take()
            return Negated(self.primary())
        return self.primary()

    def primary(self) -> Node:
        token = self.peek()
        if token is None:
            raise NotAFragment("ran out of fragment")
        if token == "(":
            self.take()
            # A condition, not an expression: the rewriter writes `if(A == 1
            # and B == 2)` with the test inside the brackets, and an expression
            # parser stops dead on the first `==`.
            node = self.condition()
            self.expect(")")
            return node
        if re.fullmatch(r"\d+(?:\.\d+)?", token):
            return Number(self.take())
        if token.startswith('"'):
            return Literal(self.take())
        if token in KEYWORDS:
            raise NotAFragment(f"a keyword is not a name: {token!r}")
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.]*", token):
            return self.named(self.take())
        raise NotAFragment(f"not a term: {token!r}")

    def named(self, name: str) -> Node:
        if self.peek() == "(" and name in ARITHMETIC:
            self.take()
            parsed = [self.expression()]
            while self.peek() == ",":
                self.take()
                parsed.append(self.expression())
            self.expect(")")
            return Call(name, tuple(parsed))
        args = self.bracketed("(", ")") if self.peek() == "(" else ""
        subscript = ""
        while self.peek() == "[":
            subscript += "[" + self.bracketed("[", "]") + "]"
        return Reference(name, args, subscript)

    def bracketed(self, opener: str, closer: str) -> str:
        """The raw text between one balanced pair, tokens rejoined as written."""
        self.expect(opener)
        depth = 1
        parts: list[str] = []
        while True:
            token = self.peek()
            if token is None:
                raise NotAFragment("unbalanced brackets")
            if token == opener:
                depth += 1
            elif token == closer:
                depth -= 1
                if depth == 0:
                    self.take()
                    break
            parts.append(self.take())
        return _join(parts)


def _join(parts: list[str]) -> str:
    """Tokens back to text, spaced the way the rewriter spaces them.

    The same spacing :func:`tokens._render` uses, including the sign rule: a
    `-` after a bracket, a comma or an operator belongs to the number after it,
    so an argument list reads `getbonus2(1, 238, -1)` rather than as a third
    argument followed by a stray minus.
    """
    out = ""
    signing = False
    for part in parts:
        glued = (
            not out
            or signing
            or part in ")],."
            or out[-1] in "([."
            or (part in "([" and (out[-1].isalnum() or out[-1] in "_)]\""))
        )
        out += part if glued else " " + part
        signing = part == "-" and out[:-1].rstrip()[-1:] in SIGNS_A_NUMBER
    return out


def parse(fragment: str) -> tuple[str, Node] | None:
    """A fragment as its leading operator and the expression that follows it.

    The operator can sit at either end. Which end it lands on is decided by
    where the term matcher chose to open the run of changed tokens, not by
    anything the game did -- `max(1, X) *` and `* max(1, X)` are the same term
    joining the same product -- so both are read the same way.

    Returns None when the fragment is not one whole expression -- a run of
    statements, a broken slice out of the middle of one, anything with an ``=``
    or an ``if`` in it. Those keep their raw form.
    """
    tokens = _tokens(fragment)
    if not tokens:
        return None
    if tokens[0] in ("if", "elif", "else"):
        parser = _Parser(tokens)
        try:
            clause = parser.clause()
        except (NotAFragment, IndexError):
            return None
        return ("", clause) if parser.at == len(parser.tokens) else None
    operator = ""
    if tokens[0] in JOINS:
        operator, tokens = tokens[0], tokens[1:]
    elif len(tokens) > 1 and tokens[-1] in JOINS:
        operator, tokens = tokens[-1], tokens[:-1]
    parser = _Parser(tokens)
    try:
        node = parser.expression()
    except NotAFragment:
        return None
    if parser.at != len(parser.tokens):
        return None
    return operator, node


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


def _contexts(node: Node) -> list[tuple[Reference, Node]]:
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
    return [pair for child in _children(node) for pair in _contexts(child)]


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
        return "-" + _bracketed(node.inner, max(PRECEDENCE.values()) + 1)
    if isinstance(node, Binary):
        rank = PRECEDENCE[node.operator]
        left = _bracketed(node.left, rank)
        # The right of a `-` or a `/` needs brackets at its own level too:
        # `a - (b - c)` is not `a - b - c`.
        return f"{left} {node.operator} {_bracketed(node.right, rank + 1)}"
    raise NotAFragment(f"nothing to render: {node!r}")


def _bracketed(node: Node, rank: int) -> str:
    text = render(node)
    if isinstance(node, Binary) and PRECEDENCE[node.operator] < rank:
        return f"({text})"
    return text


def terms(fragment: str) -> list[str] | None:
    """One fragment as its separate terms, each whole and with its own operator.

    A line that holds two objects cannot say that one of them moved, which is
    what let `+ (Companions(171) + CardBonus(14))` be reported as one addition
    when only the companion was new. Split, the card bonus is on a line of its
    own and can be paired with the multiplier it left.

    The leading operator is put at the front of every piece, including when the
    fragment carried it at the back -- the term matcher decides which end it
    lands on and the game does not, so normalising it is presentation rather
    than a change of meaning.

    None when the fragment is not one whole expression, and when it is one the
    game joins in a way that does not distribute: `/ (A * B)` is not `/ A / B`.
    """
    parsed = parse(fragment)
    if parsed is None:
        return None
    operator, node = parsed
    if operator in ("+", "-"):
        return [
            f"{sign} {_bracketed(part, PRECEDENCE['*'])}"
            for sign, part in _signed(node, operator)
        ]
    if operator == "*":
        return [
            f"* {_bracketed(part, PRECEDENCE['*'])}" for part in _factors(node)
        ]
    return None


def _signed(node: Node, sign: str) -> list[tuple[str, Node]]:
    """The addends of a sum, each with the sign it actually carries.

    `- (A - B)` is `- A` and `+ B`. Flattening without tracking the sign would
    put both under the leading operator and turn a subtraction into an addition,
    which is a wrong number rather than an untidy one.
    """
    if isinstance(node, Binary) and node.operator in ("+", "-"):
        right = sign if node.operator == "+" else _flipped(sign)
        return _signed(node.left, sign) + _signed(node.right, right)
    return [(sign, node)]


def _flipped(sign: str) -> str:
    return "-" if sign == "+" else "+"


def named(fragment: str) -> tuple[str, ...] | None:
    """Every game call a fragment names, sorted, or None if it names none.

    This is what says two term lines are the same object. Comparing the
    fragments themselves would never match -- the whole point of a move is that
    the arithmetic around the call changed -- and matching on any *shared* call
    would call `+ A` and `+ A * B` a move when the second is an addition.
    """
    parsed = parse(fragment)
    if parsed is None:
        return None
    found = references(parsed[1])
    if not found:
        return None
    return tuple(sorted(one.describe() for one in found))


def moved(before: str, after: str) -> str | None:
    """A term that left one place in a rule and arrived in another.

    Reported from the two shapes and nothing else. Where the term went -- which
    sum it joined -- is not in the fragment, and a fragment does not know its
    neighbours; saying it anyway would be the plausible-looking answer the
    first principle forbids.
    """
    was, now = read(before), read(after)
    if was is None or now is None:
        return None
    names = named(after)
    if names is None:
        return None
    listed = _listed(list(names))
    return f"{listed}, no longer {_shape(was, listed)}; now {_shape(now, listed)}"


def _shape(said: str, names: str = "") -> str:
    """The `, as a percentage bonus` half of a reading, without the names.

    The names are cut off whole when given: a call's own arguments hold commas
    (`RandomEvent("KillroyBonuses", 5, 0)`), so the first comma is not the end
    of the names.
    """
    if names and said.startswith(names + ", "):
        return said.removeprefix(names + ", ")
    return said.split(", ", 1)[1] if ", " in said else said


def bare_arithmetic(fragment: str) -> bool:
    """Whether a fragment is an arithmetic name with its brackets cut off.

    `round` on its own is the matcher having sliced through `round(...)`, and
    `Removed round` is a finding about nothing. The same class as a keyword read
    as a name, one step milder: the token is a real call, and what is missing is
    everything it was called with.
    """
    return fragment.strip() in ARITHMETIC


def holds_word(fragment: str) -> bool:
    """Whether a fragment carries one of the rewriter's own words.

    What makes bracket balance insufficient. `if X >= 1 then 1e21 else` closes
    every bracket it opens; it is still half a statement.
    """
    return bool(KEYWORDS.intersection(_tokens(fragment)))


def _is(node: Node, text: str) -> bool:
    return isinstance(node, Number) and node.text == text


def _factors(node: Node) -> list[Node]:
    if isinstance(node, Binary) and node.operator == "*":
        return _factors(node.left) + _factors(node.right)
    return [node]


def _addends(node: Node) -> list[Node]:
    if isinstance(node, Binary) and node.operator in ("+", "-"):
        return _addends(node.left) + _addends(node.right)
    return [node]


def _clauses(operator: str, node: Node) -> list[tuple[Node, str]] | None:
    """The term broken into (what it reads, how it joins), or None.

    A list because one fragment can carry more than one whole multiplier --
    `* max(1, A) * (1 + B / 100)` is two bonuses arriving together, and calling
    that one thing would have to pick which. Every clause must be a shape the
    game writes on purpose; one unrecognised factor and the whole fragment
    keeps its raw form, because a sentence covering three of four factors is
    the half-truth this module exists to refuse.
    """
    if operator == "*":
        found = []
        for factor in _factors(node):
            shape = _multiplier(factor)
            if shape is None:
                return None
            found.append((factor, shape))
        return found
    join = JOINS.get(operator)
    if join is None:
        return None
    if isinstance(node, Reference):
        return [(node, join)]
    if all(isinstance(part, Reference) for part in _addends(node)):
        return [(node, join)]
    if operator == "+":
        if (
            isinstance(node, Binary)
            and node.operator == "*"
            and isinstance(node.left, Number)
            and _bonus(node.right)
        ):
            return [(node.right, f"{join}, {node.left.text} per unit")]
        if isinstance(node, Call) and len(node.args) == 2:
            first, second = node.args
            if isinstance(first, Number) and _bonus(second):
                if node.name == "min":
                    return [(second, f"{join}, capped at {first.text}")]
                if node.name == "max":
                    return [(second, f"{join}, with a floor of {first.text}")]
    return None


def _bonus(node: Node) -> bool:
    """Whether a node is the thing a shape is a shape *of*: at least one
    reference, and nothing in it but references and numbers."""
    parts = [
        part for factor in _factors(node) for part in _addends(factor)
    ]
    return any(isinstance(p, Reference) for p in parts) and all(
        isinstance(p, (Reference, Number)) for p in parts
    )


def _capped(node: Node) -> tuple[Node, str] | None:
    """`min(X, N)` either way round: the thing, and what caps it."""
    if isinstance(node, Call) and node.name == "min" and len(node.args) == 2:
        first, second = node.args
        if isinstance(first, Number) and _bonus(second):
            return second, first.text
        if isinstance(second, Number) and _bonus(first):
            return first, second.text
    return None


def _multiplier(node: Node) -> str | None:
    """The recognised shapes of one multiplicative factor."""
    if (
        isinstance(node, Call)
        and node.name == "max"
        and len(node.args) == 2
        and _is(node.args[0], "1")
        and _bonus(node.args[1])
    ):
        return "as a multiplier, floored at 1"
    clamped = _clamped(node)
    if clamped is not None:
        return clamped
    if isinstance(node, Reference):
        return "multiplicative"
    if isinstance(node, Binary) and node.operator == "+" and _is(node.left, "1"):
        return _one_plus(node.right)
    if isinstance(node, Binary) and node.operator == "/" and _is(node.left, "1"):
        inner = _multiplier(node.right)
        if inner is None:
            return None
        if inner == "as a percentage bonus":
            return "as a percentage reduction"
        if inner == "as a multiplier":
            return "as a reduction"
        if inner.startswith("as a multiplier, "):
            return "as a reduction, " + inner.removeprefix("as a multiplier, ")
        return None
    return None


def _clamped(node: Node) -> str | None:
    """`max(1, min(N, <multiplier>))`: a multiplier held between 1 and N."""
    if not (
        isinstance(node, Call) and node.name == "max" and len(node.args) == 2
        and _is(node.args[0], "1")
    ):
        return None
    inner = node.args[1]
    if not (isinstance(inner, Call) and inner.name == "min" and len(inner.args) == 2):
        return None
    cap, factor = inner.args
    if isinstance(factor, Number):
        cap, factor = factor, cap
    if not isinstance(cap, Number):
        return None
    shape = _multiplier(factor)
    return None if shape is None else f"{shape}, held between x1 and x{cap.text}"


def _one_plus(right: Node) -> str | None:
    """The `1 + X` half of a multiplier, where X says what kind it is."""
    if isinstance(right, Binary) and right.operator == "/" and _is(right.right, "100"):
        capped = _capped(right.left)
        if capped is not None:
            return f"as a percentage bonus, capped at {capped[1]}"
        if _bonus(right.left):
            return "as a percentage bonus"
        return None
    if (
        isinstance(right, Binary)
        and right.operator == "*"
        and isinstance(right.left, Number)
        and _bonus(right.right)
    ):
        return f"as a multiplier, {right.left.text} per unit"
    if _bonus(right):
        return "as a multiplier"
    return None


def read(fragment: str) -> str | None:
    """One fragment as a sentence, or None if it has no settled reading."""
    parsed = parse(fragment)
    if parsed is None:
        return None
    operator, node = parsed
    if isinstance(node, Branch):
        return _branch(node)
    clauses = _clauses(operator, node)
    if not clauses:
        return None
    said = []
    for part, shape in clauses:
        found = references(part)
        if not found:
            return None
        said.append(f"{_listed([one.describe() for one in found])}, {shape}")
    return "; ".join(said)


def _branch(node: Branch) -> str | None:
    """A conditional clause as a sentence, or None if it reads nothing.

    The condition is named and the body is not: `t >= 70` is which branch this
    is, and that is what a reader needs to place it. What the body *does* goes
    one read per line under it -- see :func:`beneath`. The four arithmetic
    shapes that have settled readings are all bonuses, so a price tier has none,
    and inventing one here would be a plausible wrong answer.

    None when the body reads nothing at all. `if i == 0 then floor` is the
    matcher's cut with a call's brackets missing, and "a branch that reads
    nothing" is not a finding.
    """
    if not references(node.body):
        return None
    where = f"a branch for `{node.condition}`" if node.condition else "a fallback"
    return f"{where}, reading:"


def beneath(fragment: str) -> tuple[str, ...]:
    """The lines that go under a reading, one read of the game each.

    Empty for an ordinary term, whose whole maths is one line already. A
    conditional clause gets one line per read, with the arithmetic that is only
    about that read printed beside it -- copied from the build, never described,
    so nothing here can be confidently wrong.
    """
    parsed = parse(fragment)
    if parsed is None or not isinstance(parsed[1], Branch):
        return ()
    return tuple(
        f"`{one.describe()}` -- in `{tidy(render(context))}`"
        if context is not one
        else f"`{one.describe()}`"
        for one, context in _contexts(parsed[1].body)
    )


def _listed(names: list[str]) -> str:
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + f" and {names[-1]}"


def retuned(before: str, after: str) -> str | None:
    """A reading for a constant that moved, which needs no shape at all."""
    if re.fullmatch(r"-?\d+(?:\.\d+)?", before) and re.fullmatch(
        r"-?\d+(?:\.\d+)?", after
    ):
        return f"a constant, {before} becomes {after}"
    return None


def tidy(fragment: str) -> str:
    """A fragment as it should be shown: the game's own text, spaced its way."""
    return _tidy(fragment)
