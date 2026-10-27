"""What the capture view offers for a piece of code someone clicked.

Given the node selected in a body's canonical tree, this proposes the shapes
that could read it and what each would read on the build loaded:

- **pieces**: the node as a pattern, its numbers holes -- its strings, where
  it holds no number and a string is not the whole piece. A literal ``0`` or ``1`` stays written
  (``ResearchStuff("Grid_Bonus", 69, 0)``: the ``0`` is an argument, not a
  value), and the person ticks any literal in or out;
- **chain**: where the node is, or sits in, a threshold chain, the chain run
  over its input;
- **keyed**: where it is, or sits in, a chain of equality tests, read as
  ``{key: value}``;
- **fills**: where it tests a term and fills ``$`` in a text drawn before it,
  the screen's fills by key.

A hole's name is suggested from the nearest string the code gives it --
``ResearchStuff("Grid_Bonus", 69, 0)`` names ``69`` ``grid_bonus`` -- and its
type from its value: a number in (0, 1) is a chance, a whole number a range
around it. Every suggestion is only that; the page sends back what was chosen,
and the preview is run on exactly that.

The anchor offered is the rarest string literal in the selection, or, where
it holds none, in the body: rarer is nearer to unique, and a unique anchor
keeps the scope to one function.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.core.logic.canonical_render import canonical_text
from idleonwikibot.facts.shapes.anchors import Anchor, Literal, Name, scope_of, scopes
from idleonwikibot.facts.shapes.branches import Keyed
from idleonwikibot.facts.shapes.chain import Chain, chain_around
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.facts.shapes.holes import Chance, HoleType, Int, Number, Text, Words
from idleonwikibot.facts.shapes.keyed import read_keyed
from idleonwikibot.facts.shapes.pattern import PatternError
from idleonwikibot.facts.shapes.pieces import RUNS, Pieces, scopes_of

#: Literals left written by default: an argument, not a value.
WRITTEN = frozenset({0.0, 1.0})

#: The most a name may occur in the bundle and still be tried as an anchor.
RARE = 500

#: How many anchors a chain offer tries before refusing.
TRIED = 12

#: The engine's own functions, which name nothing about a value.
MATH = frozenset({"floor", "ceil", "round", "min", "max", "pow", "abs", "log", "sqrt"})


@dataclass
class HoleOffer:
    """One literal of the selection, and what it would be as a hole."""

    start: int
    end: int
    #: The literal as the code writes it.
    code: str
    value: float | str
    hole: bool
    name: str
    type: str
    low: float | None = None
    high: float | None = None

    def hole_type(self) -> HoleType:
        """The declared type this offer stands for.

        Raises:
            ValueError: If the type is not one the library has.
        """
        if self.type == "Int":
            return Int(None if self.low is None else int(self.low), None if self.high is None else int(self.high))
        if self.type == "Number":
            return Number(self.low, self.high)
        if self.type == "Chance":
            return Chance()
        if self.type == "Text":
            return Text()
        if self.type == "Words":
            return Words(" ")
        raise ValueError(f"no hole type {self.type!r}")


@dataclass
class Offer:
    """One shape that could read the selection, and what it reads now."""

    kind: str
    anchor: str | None
    #: ``(literal, occurrences in the bundle)``, rarest first.
    anchors: list[tuple[str, int]]
    #: One pattern per piece, holes written as ``$name``.
    pieces: list[str] = field(default_factory=list)
    holes: list[HoleOffer] = field(default_factory=list)
    record: Any = None
    refused: str | None = None
    #: For a chain anchored on its surroundings: the string one of its arms gives.
    holds: str | None = None
    #: The code each piece matched, as the bundle writes it: the saved test's
    #: source.
    matched: list[str] = field(default_factory=list)
    #: For a fills offer: whether the anchor is a name the compiler keeps
    #: (``SushiUPG``) rather than a string.
    anchor_name: bool = False


def snake(text: str) -> str:
    """``"Grid_Bonus"`` as ``grid_bonus``: the name a string suggests.

    A string with underscores already says where its words break
    (``"RoG_BonusQTY"`` is ``rog_bonusqty``); one without is split at its
    capitals (``"TinyCogsPerDay"`` is ``tiny_cogs_per_day``).
    """
    spaced = text if "_" in text else re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", text)
    cleaned = re.sub(r"[^0-9A-Za-z]+", "_", spaced).strip("_").lower()
    return cleaned or "value"


def hole_offers(selected: list[Canon]) -> list[HoleOffer]:
    """Every literal of the selected pieces, numbers holed by default, names
    suggested and distinct across the pieces."""
    parents = {id(child): node for piece in selected for node in piece.walk() for child in node.children}
    offers: list[HoleOffer] = []
    used: dict[str, int] = {}
    spans = {(node.start, node.end): node for piece in selected for node in piece.walk()}
    for node in sorted(spans.values(), key=lambda one: one.start):
        if node.kind not in {"num", "str"} or node.value is None:
            continue
        name = _suggested(node, parents)
        used[name] = used.get(name, 0) + 1
        if used[name] > 1:
            name = f"{name}_{used[name]}"
        kind, low, high = _suggested_type(node.value)
        holed = isinstance(node.value, float) and node.value not in WRITTEN
        offers.append(HoleOffer(node.start, node.end, node.label, node.value, holed, name, kind, low, high))
    # Pieces of strings alone hold no number to read; their strings are the
    # values -- all but a string that is a whole piece, which as a hole would
    # leave a pattern of nothing but the hole.
    whole = {(piece.start, piece.end) for piece in selected}
    if not any(one.hole for one in offers):
        offers = [
            replace(one, hole=True) if isinstance(one.value, str) and (one.start, one.end) not in whole else one
            for one in offers
        ]
    return offers


def _suggested(node: Canon, parents: dict[int, Canon]) -> str:
    """The name of the nearest string the code gives this literal."""
    current = parents.get(id(node))
    while current is not None:
        strings = [one for one in current.children if one.kind == "str" and one is not node]
        if current.kind in {"call", "method"} and strings:
            return snake(str(strings[0].value))
        if current.kind == "index" and current.children[0].kind in {"attr", "name"}:
            return snake(current.children[0].label)
        if current.kind == "call" and current.label not in MATH:
            return snake(current.label)
        current = parents.get(id(current))
    return "value"


def _suggested_type(value: float | str) -> tuple[str, float | None, float | None]:
    if isinstance(value, str):
        return ("Words", None, None) if " " in value.strip() else ("Text", None, None)
    if 0 < value < 1:
        return "Chance", None, None
    if value.is_integer():
        low = 0.0 if value >= 0 else value * 2
        return "Int", low, max(10.0, abs(value) * 2)
    return "Number", min(0.0, value * 2), max(1.0, value * 2)


def anchors_for(selected: list[Canon], body: Canon, source: bytes) -> list[tuple[str, int]]:
    """String literals to anchor on, rarest in the bundle first."""
    inside = [
        one for piece in selected for one in piece.walk()
        if one.kind == "str" and isinstance(one.value, str) and one.value
    ]
    pool = inside or [one for one in body.walk() if one.kind == "str" and isinstance(one.value, str) and one.value]
    counted = {str(one.value): source.count(one.label.encode()) for one in pool}
    return sorted(counted.items(), key=lambda item: (item[1], item[0]))


def pieces_offer(
    selected: list[Canon],
    body: Canon,
    where: Where,
    source: bytes,
    chosen: list[HoleOffer] | None = None,
    anchor: str | None = None,
) -> Offer:
    """The selected pieces, their chosen literals holes, read on this build as
    the declaration would read them: from the anchor across the whole bundle."""
    holes = chosen if chosen is not None else hole_offers(selected)
    anchors = anchors_for(selected, body, source)
    # A rule is declared on its own branch or function, which is the scope: an
    # anchor would send the read across the whole bundle. The page may still
    # choose one; "" is the choice of none.
    if anchor is None:
        anchor = None if where.located else (anchors[0][0] if anchors else None)
    elif anchor == "":
        anchor = None
    named = {(one.start, one.end): f"${one.name}" for one in holes if one.hole}
    patterns = [canonical_text(piece, named) for piece in selected]
    offer = Offer("pieces", anchor, anchors, patterns, holes)
    try:
        shape = Pieces(
            pieces=tuple(patterns),
            holes={one.name: one.hole_type() for one in holes if one.hole},
            anchor=Literal(anchor) if anchor is not None else None,
        )
        trees = scopes_of(where.root if anchor is not None else where.body, source, shape.anchor)
        found = shape.found(trees, source)
        offer.record = shape.values(trees, source)
        offer.matched = [_code(source, one.node) for one in found]
    except (FactNotFound, PatternError, ValueError) as error:
        offer.refused = str(error)
    return offer


def chain_offer(selected: Canon, body: Canon, where: Where, source: bytes, kind: str = "chain") -> Offer | None:
    """The threshold chain the selection is or sits in, run; None where there is none.

    ``kind="keyed"`` reads the same chain as ``{key: value}`` instead
    (:mod:`facts.shapes.keyed`), and is offered only where it reads.

    A chain that is the whole of a rule's value is declared on the rule's
    branch and needs no anchor; any other is anchored on its rarest string.
    """
    chain = chain_around(body, selected.start, selected.end)
    if chain is None:
        return None
    reader: type[Chain] | type[Keyed] = Keyed if kind == "keyed" else Chain
    if kind == "keyed":
        try:
            read_keyed(chain)
        except FactNotFound:
            return None
    whole = (chain.start, chain.end) == (body.start, body.end) and where.branch is not None
    anchors = [] if whole else anchors_for([chain], body, source)
    offer = Offer(kind, None, anchors, [canonical_text(chain)], matched=[_code(source, chain)])
    if not anchors:
        try:
            offer.record = reader()(where.body, source)
        except FactNotFound as error:
            offer.refused = str(error)
        return offer
    # The rarest string may sit in another chain too; the first that names
    # this chain alone is the anchor. Where none does, a string of the code
    # around the chain sets the scope and the chain's rarest string picks it.
    tries: list[tuple[Literal, str | None]] = [(Literal(one), None) for one, _count in anchors[:TRIED]]
    tries += [(Literal(one), anchors[0][0]) for one, _count in _around(where, source)[:TRIED]]
    for scope, holds in tries:
        try:
            offer.record = reader(anchor=scope, holds=holds)(where.root, source)
        except FactNotFound as error:
            offer.refused = offer.refused or str(error)
            continue
        offer.anchor, offer.holds, offer.refused = scope.value, holds, None
        break
    return offer


def fills_offer(selected: Canon, body: Canon, where: Where, source: bytes) -> Offer | None:
    """The fills of a screen's text, where the selection tests a term and fills
    ``$`` in the text a statement before it drew; None where it does not.

    The start is that statement's right-hand side with the tested terms as the
    holes (:mod:`facts.shapes.fills`); the terms must be names or attributes
    the start holds, and a key names them in the order the code writes them.
    """
    replaced = [
        one for one in selected.walk()
        if one.kind == "method" and one.label == "replace" and len(one.children) == 4
        and one.children[2].kind == "str" and one.children[2].value == "$"
    ]
    if not replaced:
        return None
    text_term = replaced[0].children[1]
    block, at = _block_of(body, selected)
    if block is None:
        return None
    tested = _tested_terms(selected)
    for statement in reversed(block.children[:at]):
        for assign in (one for one in statement.walk() if one.kind == "assign" and one.children):
            if assign.children[0].digest != text_term.digest:
                continue
            start = assign.children[-1]
            if any(one.kind == "method" and one.label == "replace" for one in start.walk()):
                # Another fill of the text, not the read that draws it.
                continue
            subjects = _outermost([one for one in start.walk() if one.digest in tested])
            if subjects:
                return _fills_of(subjects, start, statement, selected, body, where, source)
    return None


def _arms_of(fills: Fills, node: Node, source: bytes) -> list[Canon]:
    """The statements after the start that fill a mark: the code the record's
    keys are read from, so a test made from it reads every key."""
    start = min(fills.starts(scopes_of(node, source, fills.anchor), source), key=lambda one: one.block)
    return [
        one for one in start.following
        if fills.read_after(replace(start, following=(one,)), source)
    ]


def _in(node: Canon, text: str) -> bool:
    """Whether ``node`` holds the string ``text``."""
    return any(one.kind == "str" and one.value == text for one in node.walk())


def _tested_terms(selected: Canon) -> set[bytes]:
    """The digests of the terms the selection tests: ``S == n`` and ``contains(list, S)``."""
    found: set[bytes] = set()
    for one in selected.walk():
        if one.kind == "binary" and one.label in {"==", "==="} and len(one.children) == 2:
            first, second = one.children
            if "num" in {first.kind, second.kind} and {first.kind, second.kind} != {"num"}:
                found.add((second if first.kind == "num" else first).digest)
        elif one.kind == "method" and one.label == "contains" and len(one.children) == 3:
            found.add(one.children[2].digest)
    return found


def _outermost(nodes: list[Canon]) -> list[Canon]:
    """``nodes`` in the code's order, one of each term, none inside another."""
    kept: list[Canon] = []
    for one in sorted(nodes, key=lambda two: (two.start, -two.end)):
        if one.kind in {"num", "str"} or any(two.start <= one.start and one.end <= two.end for two in kept):
            continue
        kept.append(one)
    return kept


def _block_of(body: Canon, selected: Canon) -> tuple[Canon | None, int]:
    """The innermost block or sequence holding ``selected`` in one of its
    statements, and that statement's place in it."""
    found: tuple[Canon | None, int] = (None, 0)
    for node in body.walk():
        if node.kind not in RUNS:
            continue
        for at, child in enumerate(node.children):
            if child.start <= selected.start and selected.end <= child.end and (
                found[0] is None or node.end - node.start <= found[0].end - found[0].start
            ):
                found = (node, at)
    return found


def _fills_of(
    subjects: list[Canon], start: Canon, statement: Canon, selected: Canon, body: Canon, where: Where, source: bytes
) -> Offer:
    names: dict[tuple[int, int], str] = {}
    used: set[str] = set()
    parents = {id(child): node for node in start.walk() for child in node.children}
    for subject in subjects:
        name = _suggested(subject, parents)
        while name in used:
            name += "_2"
        used.add(name)
        for one in start.walk():
            if one.digest == subject.digest:
                names[(one.start, one.end)] = f"${name}"
    pattern_text = canonical_text(start, names)
    offer = Offer("fills", None, [], [pattern_text], matched=[_code(source, statement), _code(source, selected)])
    own = [one for one, _count in anchors_for([start], body, source) if _in(start, one)]
    counts = {one.label: source.count(one.label.encode()) for one in start.walk() if one.kind == "member"}
    named = sorted((one for one, count in counts.items() if count <= RARE), key=lambda one: (counts[one], one))
    around = [one for one, _count in anchors_for([start], body, source)]
    tries: list[Anchor | None] = [None] if where.located else [
        *(Literal(one) for one in own[:TRIED]), *(Name(one) for one in named[:TRIED]),
        *(Literal(one) for one in around[:TRIED] if one not in own),
    ]
    for scope in tries:
        try:
            fills = Fills(start=pattern_text, anchor=scope)
            node = where.body if scope is None else where.root
            offer.record = fills(node, source)
        except (FactNotFound, PatternError, ValueError) as error:
            offer.refused = offer.refused or str(error)
            continue
        offer.anchor = scope.value if isinstance(scope, Literal) else scope.name if isinstance(scope, Name) else None
        offer.anchor_name = isinstance(scope, Name)
        offer.refused = None
        offer.matched = [_code(source, statement), *(_code(source, one) for one in _arms_of(fills, node, source))]
        break
    offer.anchors = [(offer.anchor, source.count(offer.anchor.encode()))] if offer.anchor else []
    return offer


def _around(where: Where, source: bytes) -> list[tuple[str, int]]:
    """The strings of the function around the body, rarest first: the context
    that tells a chain apart from its copies elsewhere."""
    outer = scope_of(where.body.parent, where.root) if where.body.parent is not None else where.body
    found: dict[str, int] = {}
    at = source.find(b'"', outer.start_byte, outer.end_byte)
    while at != -1:
        node = outer.descendant_for_byte_range(at, at + 1)
        while node is not None and node.start_byte == at and node.type != "string":
            node = node.parent
        if node is not None and node.type == "string" and node.start_byte == at:
            raw = source[node.start_byte : node.end_byte]
            value = raw[1:-1].decode("utf-8", "replace")
            if value and not (where.body.start_byte <= at < where.body.end_byte):
                found[value] = source.count(raw)
            at = source.find(b'"', node.end_byte, outer.end_byte)
            continue
        at = source.find(b'"', at + 1, outer.end_byte)
    return sorted(found.items(), key=lambda item: (item[1], item[0]))


@dataclass(frozen=True)
class Where:
    """Where the clicked body is: the bundle's root, the body's own syntax node,
    and, for a rule, its block and key."""

    root: Node
    body: Node
    branch: tuple[str, str] | None = None
    #: The function, for a rule that is a whole function.
    block: str | None = None

    @property
    def located(self) -> bool:
        """Whether the body is one a fact is declared on, so needs no anchor."""
        return self.branch is not None or self.block is not None


def offers(
    selected: list[Canon], body: Canon, where: Where, source: bytes, chosen: Mapping[str, Any] | None = None
) -> list[Offer]:
    """Every shape offered for the selected pieces, the pieces first; a chain is
    offered for the last piece selected.

    Args:
        chosen: What the page sent back: ``holes`` and ``anchor``.
    """
    holes = [HoleOffer(**one) for one in chosen["holes"]] if chosen and chosen.get("holes") else None
    anchor = chosen.get("anchor") if chosen else None
    # A piece inside another piece is read by that one already.
    outer = [
        one for one in selected
        if not any(other is not one and other.start <= one.start and one.end <= other.end for other in selected)
    ]
    found = [pieces_offer(outer, body, where, source, holes, anchor)]
    for kind in ("chain", "keyed"):
        offered = chain_offer(selected[-1], body, where, source, kind)
        if offered is not None:
            found.append(offered)
    filling = fills_offer(selected[-1], body, where, source)
    if filling is not None:
        found.append(filling)
    return found


def _code(source: bytes, node: Canon) -> str:
    return source[node.start : node.end].decode("utf-8", "replace")


def body_tree(body: Node, source: bytes) -> Canon:
    """The canonical tree of a body, as its shapes will see it."""
    return scopes(body, source, None)[0]
