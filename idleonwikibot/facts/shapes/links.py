"""Readers for chains of tests on a number, link by link, on the canonical tree.

A table the game writes as ``a == t || b == t ? 1 : t >= 500 ? ... : 0`` is a
chain of links, each a test and what it gives. These read one link's parts by
pattern, so a fact reading such a chain says which links it expects and in what
order, and refuses where the chain holds another kind. Each number read and
each hole matched is logged with its span, so a trace places the values.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.reading import log
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType, Int, Number
from idleonwikibot.facts.shapes.pattern import hold, is_hole, lone_term, matches, pattern


def number_of(node: Canon) -> float | None:
    """A number the code writes, a negative one included; None for anything else."""
    if node.kind == "num" and isinstance(node.value, float):
        log(node, node.value)
        return node.value
    if node.kind == "unary" and node.label == "-" and node.children:
        inner = number_of(node.children[0])
        return None if inner is None else -inner
    return None


def read_on(wanted: str, node: Canon, holes: Mapping[str, HoleType]) -> dict[str, Json] | None:
    """The holes of the pattern ``wanted`` matched on ``node`` itself, or None
    where it does not match or a hole does not read; the match's locals hold
    for the rest of the reading (:func:`~facts.shapes.pattern.hold`)."""
    tree = pattern(wanted)
    if _cannot_match(tree, node):
        return None
    for binding in matches(tree, node):
        try:
            found = {name: holes[name].read(code) for name, code in binding.items() if name in holes}
        except HoleRefused:
            continue
        for name, value in found.items():
            log(binding[name], value)
        hold(binding)
        return found
    return None


def _cannot_match(p: Canon, t: Canon) -> bool:
    """Whether ``p`` cannot match ``t`` itself, by the first test matching
    makes: a different node, where neither is a sequence, a bare name or a
    lone term."""
    if is_hole(p) or p.kind in {"block", "seq", "name"} or t.kind == "seq" or lone_term(p) is not None:
        return False
    return p.kind != t.kind or p.label != t.label


def tests_of(test: Canon) -> tuple[Canon, ...]:
    """The parts of an ``||``; the test itself where there is none."""
    return test.children if test.kind == "binary" and test.label == "||" else (test,)


def subject_of(test: Canon) -> str | None:
    """What a test of ``subject == n`` compares, in its first part."""
    first = tests_of(test)[0]
    if first.kind != "binary" or first.label != "==":
        return None
    return next((text(one) for one in first.children if number_of(one) is None), None)


def listed_by(test: Canon, subject: str) -> list[float] | None:
    """The numbers ``subject == n || ...`` tests, in the code's order; None for
    another test."""
    numbers = []
    for one in tests_of(test):
        if one.kind != "binary" or one.label != "==" or len(one.children) != 2:
            return None
        found = [number_of(side) for side in one.children if text(side) != subject]
        if len(found) != 1 or found[0] is None:
            return None
        numbers.append(found[0])
    return numbers


def keyed_links(node: Canon) -> tuple[list[tuple[int, list[float]]], Canon]:
    """The links ``subject == n || ... ? kind : rest`` from ``node``, each test's
    numbers with the kind it gives, and the code after the last."""
    links: list[tuple[int, list[float]]] = []
    while node.kind == "ternary" and len(node.children) == 3:
        test, arm, rest = node.children
        subject = subject_of(test)
        values = listed_by(test, subject) if subject is not None else None
        kind = number_of(arm)
        if values is None or kind is None:
            break
        links.append((int(kind), values))
        node = rest
    return links, node


def merged(links: list[tuple[int, list[float]]], by_kind: bool = True) -> dict[str, Json]:
    """The numbers each kind is given for, every link of a kind merged: by kind,
    or in the order the code first gives each kind."""
    listed: dict[int, set[float]] = {}
    for kind, values in links:
        listed.setdefault(kind, set()).update(values)
    ordered = sorted(listed.items()) if by_kind else list(listed.items())
    return {str(kind): [*sorted(values)] for kind, values in ordered}


def kind_rule(chain: Canon) -> dict[str, Json] | None:
    """A rule giving a kind by a number: ``listed`` numbers per kind, then each
    of ``ranges`` (``n >= start ? min(floor(n / per) % modulo, most)``), then the
    number ``otherwise``; None where the chain is another shape."""
    links, node = keyed_links(chain)
    ranges: list[Json] = []
    holes: dict[str, HoleType] = {"start": Number(), "per": Number(), "modulo": Int(), "most": Int()}
    while node.kind == "ternary" and len(node.children) == 3:
        test, arm, rest = node.children
        start = read_on("$_ >= $start", test, holes)
        step = read_on("min(floor($_ / $per) % $modulo, $most)", arm, holes)
        if start is None or step is None:
            break
        ranges.append({"start": start["start"], "per": step["per"], "modulo": step["modulo"], "most": step["most"]})
        node = rest
    otherwise = number_of(node)
    if otherwise is None:
        return None
    return {"listed": merged(links), "ranges": ranges, "otherwise": int(otherwise)}


#: The syntax node types an expression is built of, short of a statement or a call's own arguments.
EXPRESSION = frozenset({
    "binary_expression", "unary_expression", "parenthesized_expression", "member_expression",
    "subscript_expression", "ternary_expression", "sequence_expression", "assignment_expression",
    "augmented_assignment_expression", "call_expression", "arguments",
})


def climb(node: Node, through: frozenset[str] | set[str]) -> Node:
    """The outermost node above ``node`` reached through parents of the types
    ``through``: the expression an anchor sits in, without canonicalising the
    function around it."""
    while node.parent is not None and node.parent.type in through:
        node = node.parent
    return node


@dataclass(frozen=True, slots=True)
class KindRule:
    """A hole: :func:`kind_rule` of its code, which must list numbers per kind
    and give ranges."""

    def read(self, node: Canon) -> dict[str, Json]:
        rule = kind_rule(node)
        if rule is None or not rule["listed"] or not rule["ranges"]:
            raise HoleRefused(f"`{text(node)[:60]}` is no rule giving a kind by a number")
        return rule

    def describe(self) -> str:
        return "a rule giving a kind by a number"


@dataclass(frozen=True, slots=True)
class Listed:
    """A hole: the links ``subject == n || ... ? kind : rest`` from its code,
    merged (:func:`keyed_links`, :func:`merged`); with ``by_number``, each
    number tested as a whole number, by the kind it is given."""

    by_kind: bool = True
    by_number: bool = False

    def read(self, node: Canon) -> dict[str, Json]:
        links, _rest = keyed_links(node)
        if self.by_number:
            return {str(int(number)): kind for kind, numbers in links for number in numbers}
        return merged(links, by_kind=self.by_kind)

    def describe(self) -> str:
        return "links of a kind to the numbers given it"
