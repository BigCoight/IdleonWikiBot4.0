"""Parse and evaluate the language the rule pages are written in.

Half of the value check. :mod:`tools.against_bare_values` feeds the same
environment to this and to :mod:`tools.value_bundle`, and compares the two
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
    "floor": lambda x: float(math.floor(x)),
    "ceil": lambda x: float(math.ceil(x)),
    "round": lambda x: float(math.floor(x + 0.5)),
    "abs": abs,
    "pow": lambda a, b: float(a) ** float(b),
    "sqrt": math.sqrt,
}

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
