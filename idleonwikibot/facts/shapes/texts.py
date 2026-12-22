"""Holes that read the text a call is handed: a value built from literals, a
text spliced from literals and named terms, the lists it reads, and a term by
its name.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped
from idleonwikibot.core.extract.errors import UnknownIdentifier, UnsupportedConstruct
from idleonwikibot.core.extract.evaluate import Evaluator
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.values import json_of
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.core.logic.term_names import term_name
from idleonwikibot.facts.shapes.holes import HoleRefused
from idleonwikibot.facts.shapes.inside import Around
from idleonwikibot.facts.shapes.payouts import syntax_of


@dataclass(frozen=True, slots=True)
class Folded(Around):
    """The value of code built from literals alone, as the evaluator folds it
    (``"a" + "b"`` is ``"ab"``); None where it reads anything else."""

    def read_in(self, node: Canon, source: bytes, root: Node) -> Json:
        try:
            return json_of(Evaluator().evaluate(syntax_of(node, root)))
        except (UnsupportedConstruct, UnknownIdentifier, KeyError, IndexError, TypeError):
            return None

    def describe(self) -> str:
        return "a value built from literals"


@dataclass(frozen=True, slots=True)
class Joined(Around):
    """A text joined with ``+`` from literals and named terms, as its parts --
    each a literal, or ``{"term": name}`` as :func:`core.logic.term_names.term_name`
    names it -- in order; None unless it holds both, or where a part is neither."""

    def read_in(self, node: Canon, source: bytes, root: Node) -> list[Json] | None:
        parts: list[Json] = []
        for operand in _operands(syntax_of(node, root), source):
            if operand.type == "string":
                parts.append(literal(operand, source))
                continue
            name = term_name(operand)
            if name is None:
                return None
            parts.append({"term": name})
        texts = sum(1 for part in parts if isinstance(part, str))
        return parts if texts and texts < len(parts) else None

    def describe(self) -> str:
        return "a text spliced from literals and terms"


def _operands(node: Node, source: bytes) -> list[Node]:
    """The operands of a chain of ``+``, left to right."""
    node = unwrapped(node)
    operator = node.child_by_field_name("operator") if node.type == "binary_expression" else None
    if operator is not None and text_of(operator, source) == "+":
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if left is not None and right is not None:
            return _operands(left, source) + _operands(right, source)
    return [node]


@dataclass(frozen=True, slots=True)
class MemberNames:
    """The names of every member the code reads whose name starts with ``prefix``,
    of any object, sorted: the lists a text reads (``this._DeadDialogue[...]``)."""

    prefix: str

    def read(self, node: Canon) -> list[Json]:
        return [*sorted({one.label for one in node.walk() if one.kind == "member" and one.label.startswith(self.prefix)})]

    def describe(self) -> str:
        return f"the members named {self.prefix}..."


@dataclass(frozen=True, slots=True)
class Term(Around):
    """The term the code reads, as :func:`core.logic.term_names.term_name` names
    it: ``c.asNumber(this._GenINFO[160])`` reads ``this._GenINFO[160]``,
    ``c.randomFloatBetween(.6,1)`` reads ``random.randomFloatBetween(0.6,1)``.
    Arithmetic or a literal refuses."""

    def read_in(self, node: Canon, source: bytes, root: Node) -> str:
        name = term_name(syntax_of(node, root))
        if name is None:
            raise HoleRefused(f"`{text(node)[:60]}` is not a term")
        return name

    def describe(self) -> str:
        return "a term, by name"
