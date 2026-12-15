"""Parsing one fragment of a rewritten rule into a tree, or refusing it whole."""

from __future__ import annotations

import re

from idleonwikibot.core.diff.fragment_nodes import (
    ARITHMETIC,
    COMPARISONS,
    JOINS,
    KEYWORDS,
    THEN,
    Binary,
    Branch,
    Call,
    Literal,
    Negated,
    Node,
    NotAFragment,
    Number,
    Reference,
)
from idleonwikibot.core.logic.tokens import (
    SIGNS_A_NUMBER,
    TokenCursor,
    spaced_tokens,
    tokenize,
)


class _Parser(TokenCursor):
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
        condition = spaced_tokens(self.tokens[start : self.at])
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

    The same spacing :func:`tokens.spaced_tokens` uses, including the sign rule: a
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
    tokens = tokenize(fragment)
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
