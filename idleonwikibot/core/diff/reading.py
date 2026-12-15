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

from idleonwikibot.core.diff.fragment_nodes import (
    ARITHMETIC,
    JOINS,
    KEYWORDS,
    PRECEDENCE,
    Binary,
    Branch,
    Call,
    Node,
    Number,
    Reference,
    bracketed,
    contexts,
    references,
    render,
    tidy_spaces,
)
from idleonwikibot.core.diff.fragment_parser import parse
from idleonwikibot.core.logic.tokens import tokenize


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
            f"{sign} {bracketed(part, PRECEDENCE['*'])}"
            for sign, part in _signed(node, operator)
        ]
    if operator == "*":
        return [
            f"* {bracketed(part, PRECEDENCE['*'])}" for part in _factors(node)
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
    return bool(KEYWORDS.intersection(tokenize(fragment)))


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
        found: list[tuple[Node, str]] = []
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
    said: list[str] = []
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
        for one, context in contexts(parsed[1].body)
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
    return tidy_spaces(fragment)
