"""Parse and evaluate the language the rule pages are written in.

Half of the value check. :mod:`core.tools.checks.against_bare_values` feeds the same
environment to this and to :mod:`core.tools.checks.value_bundle`, and compares the two
answers; nothing here knows that, and nothing here imports the rewriter.

**Written independently of the code it checks.** A parser that shared the
renderer's own helpers would agree with it about a mistake as readily as about
a fact, which is the whole reason for having two.

The language is small: numbers, strings, names, dotted paths, subscripts,
calls, `not`, the comparisons, `and`/`or`, `in`, the cache's `is set`, and
`if A then B else C` as a value.
"""

from __future__ import annotations

import math
import re
from typing import Any

#: One token of a rendered rule. Order matters: the two-character operators
#: come before the one-character ones, or `<=` reads as `<` then `=`.
_TOKEN = re.compile(
    r'"[^"]*"'
    r"|\d+(?:\.\d+)?"
    r"|[A-Za-z_]\w*"
    r"|==|!=|<=|>=|\+=|-=|\*=|/="
    r"|\S"
)

#: What a name means in the page's own arithmetic, evaluated rather than
#: treated as an opaque read. Everything else is the game and is a leaf.
MATHS: dict[str, Any] = {
    "max": max,
    "min": min,
    "floor": lambda x: _whole(x, math.floor),
    "ceil": lambda x: _whole(x, math.ceil),
    "round": lambda x: _whole(x + 0.5, math.floor),
    "abs": abs,
    "pow": lambda a, b: _power(a, b),
    "sqrt": math.sqrt,
}

def _whole(value: Any, how: Any) -> float:
    """`Math.floor` and friends, which pass `NaN` and `Infinity` through.

    Python's raise on both. The game does not, and the rules that overflow
    reach a `floor` with the overflow still in their hands.
    """
    found = float(value)
    if math.isnan(found) or math.isinf(found):
        return found
    return float(how(found))


def _power(base: Any, exponent: Any) -> float:
    """`Math.pow`, which gives a number for every pair of numbers.

    Python does not. A negative base with a fractional exponent returns a
    *complex*, and a large one raises `OverflowError`; JavaScript gives `NaN`
    and `Infinity`. Following Python here made 20 real rules unrunnable, and the
    comparison is against the game rather than against Python.
    """
    try:
        found = float(base) ** float(exponent)
    except OverflowError:
        return math.inf
    except (TypeError, ValueError, ZeroDivisionError):
        return math.nan
    return found if isinstance(found, float) else math.nan


#: The page writes a boolean out; the bundle's `true` becomes 1. Both sides
#: have to spell it the same way or the read looks like two different reads.
_BOOLEANS = {"true": 1.0, "false": 0.0}

_COMPARISONS = frozenset({"==", "!=", "<", "<=", ">", ">="})
_SUM = frozenset({"+", "-"})
_PRODUCT = frozenset({"*", "/", "%"})


class Unsupported(Exception):
    """The page said something this parser was not taught."""


def tokenise(text: str) -> list[str]:
    return _TOKEN.findall(text)


class Parser:
    """A precedence parser over the tokens of one rendered expression."""

    def __init__(self, tokens: list[str]) -> None:
        self.tokens = tokens
        self.at = 0

    def peek(self, ahead: int = 0) -> str:
        position = self.at + ahead
        return self.tokens[position] if position < len(self.tokens) else ""

    def take(self) -> str:
        token = self.peek()
        if not token:
            raise Unsupported("ran off the end")
        self.at += 1
        return token

    def expect(self, token: str) -> None:
        if self.take() != token:
            raise Unsupported(f"expected {token!r}")

    # -- the grammar, lowest precedence first --------------------------

    def expression(self) -> Any:
        if self.peek() == "if":
            self.take()
            condition = self.expression()
            self.expect("then")
            consequence = self.expression()
            self.expect("else")
            return ("if", condition, consequence, self.expression())
        return self.disjunction()

    def disjunction(self) -> Any:
        left = self.conjunction()
        while self.peek() == "or":
            self.take()
            left = ("or", left, self.conjunction())
        return left

    def conjunction(self) -> Any:
        left = self.negation()
        while self.peek() == "and":
            self.take()
            left = ("and", left, self.negation())
        return left

    def negation(self) -> Any:
        if self.peek() == "not" and self.peek(1) != "in":
            self.take()
            return ("not", self.negation())
        return self.comparison()

    def comparison(self) -> Any:
        left = self.sum()
        token = self.peek()
        if token in _COMPARISONS:
            self.take()
            return ("compare", token, left, self.sum())
        if token == "in":
            self.take()
            return ("in", left, self.sum())
        if token == "not" and self.peek(1) == "in":
            self.take()
            self.take()
            return ("not", ("in", left, self.sum()))
        # `X is set` / `X is not set` -- the cache probe, a question about
        # whether a value has been worked out yet (decision 65).
        if token == "is":
            self.take()
            negated = self.peek() == "not"
            if negated:
                self.take()
            self.expect("set")
            probe: Any = ("probe", left)
            return ("not", probe) if negated else probe
        return left

    def sum(self) -> Any:
        left = self.product()
        while self.peek() in _SUM:
            operator = self.take()
            left = ("arith", operator, left, self.product())
        return left

    def product(self) -> Any:
        left = self.unary()
        while self.peek() in _PRODUCT:
            operator = self.take()
            left = ("arith", operator, left, self.unary())
        return left

    def unary(self) -> Any:
        if self.peek() == "-":
            self.take()
            return ("negate", self.unary())
        return self.postfix()

    def postfix(self) -> Any:
        node = self.primary()
        while True:
            token = self.peek()
            if token == "(":
                self.take()
                node = ("call", node, self.arguments(")"))
            elif token == "[":
                self.take()
                index = self.expression()
                self.expect("]")
                node = ("index", node, index)
            elif token == "." and re.fullmatch(r"\w+", self.peek(1) or ""):
                self.take()
                node = ("member", node, self.take())
            else:
                return node

    def arguments(self, closer: str) -> list[Any]:
        found: list[Any] = []
        if self.peek() == closer:
            self.take()
            return found
        while True:
            found.append(self.expression())
            token = self.take()
            if token == closer:
                return found
            if token != ",":
                raise Unsupported(f"expected , or {closer}")

    def primary(self) -> Any:
        token = self.take()
        if token == "(":
            inner = self.expression()
            # `t in (9, 11, 26)` -- the membership fold writes its values as a
            # bracketed list, which is not one expression in brackets.
            if self.peek() == ",":
                self.take()
                return ("list", [inner, *self.arguments(")")])
            self.expect(")")
            return inner
        if token == "[":
            return ("list", self.arguments("]"))
        if token.startswith('"'):
            return ("text", token[1:-1])
        if re.fullmatch(r"\d+(?:\.\d+)?", token):
            return ("number", float(token))
        # The page spells a boolean out and the bundle's converter turns `true`
        # into 1. Left as a name they are two different reads of the same thing,
        # and the checker reports the rule as spelled differently on each side
        # rather than comparing it.
        if token in _BOOLEANS:
            return ("number", _BOOLEANS[token])
        if re.fullmatch(r"[A-Za-z_]\w*", token):
            return ("name", token)
        raise Unsupported(f"token {token!r}")


def parse(text: str) -> Any:
    """One rendered expression as a tree, or :class:`Unsupported`."""
    parser = Parser(tokenise(text))
    node = parser.expression()
    if parser.at != len(parser.tokens):
        raise Unsupported(f"trailing {parser.peek()!r}")
    return node
