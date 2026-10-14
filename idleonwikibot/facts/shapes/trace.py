"""Where a fact reads its values: the code, and the spans a reader matched.

:func:`trace` reads one fact on one build the way the extract stage does, and
returns the function it reads, the spans it matched with what each gave, and
the refusal where it refused. The app draws the function with the spans
marked; nothing here changes how a fact is read.

A reader written by hand has no spans: its function is shown, and it is said
to be read by hand. A span is never guessed.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from tree_sitter import Node, Tree

from idleonwikibot import paths
from idleonwikibot.core.extract.facts import (
    Fact,
    FactNotFound,
    WholeFile,
    pointed,
)
from idleonwikibot.core.extract.locate import Definition
from idleonwikibot.core.logic.canonical import Canon, number_value, text
from idleonwikibot.facts.shapes.anchors import scopes
from idleonwikibot.facts.shapes.chain import (
    Chain,
    ChainRead,
    find_chain,
    limit_nodes,
    run_chain,
)
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.facts.shapes.keyed import Keyed, keyed_arms
from idleonwikibot.facts.shapes.pieces import Found, PieceRefused, Pieces, scopes_of

#: The kinds of mark: a piece's whole match, a hole, a chain, one of its
#: thresholds or keys, a fill's arm, and the nearest code of a refusal.
KINDS = ("piece", "hole", "chain", "step", "key", "arm", "near")


@dataclass(frozen=True, slots=True)
class Mark:
    """A span of the bundle and what it was read as."""

    start: int
    end: int
    label: str
    kind: str


@dataclass(frozen=True, slots=True)
class Trace:
    """One fact on one build."""

    #: ``pieces``, ``chain``, ``keyed``, ``fills`` or ``hand``.
    how: str
    #: The function the fact reads, None where there is none to draw.
    body: Canon | None
    marks: tuple[Mark, ...]
    #: Why the build gave no value; None where it did.
    refused: str | None = None
    #: A hand reader's file, relative to the repository.
    reader: str | None = None


def trace(fact: Fact[Any], tree: Tree, source: bytes, definitions: list[Definition] | None) -> Trace:
    """``fact`` read on the build ``tree``.

    ``definitions`` is the build's function definitions, or None for a fact read
    from the whole bundle.
    """
    try:
        node = pointed(tree, source, fact.at, definitions)
    except FactNotFound as error:
        return Trace(_how(fact), None, (), str(error), _reader_file(fact))
    reader = fact.read
    try:
        if isinstance(reader, Pieces):
            return _pieces(reader, node, source)
        if isinstance(reader, Chain):
            return _chain(reader, node, source)
        if isinstance(reader, Keyed):
            return _keyed(reader, node, source)
        if isinstance(reader, Fills):
            return _fills(reader, node, source)
    except FactNotFound as error:
        return Trace(_how(fact), None, (), str(error))
    return _hand(fact, node, source)


def _how(fact: Fact[Any]) -> str:
    for how, kind in (("pieces", Pieces), ("chain", Chain), ("keyed", Keyed), ("fills", Fills)):
        if isinstance(fact.read, kind):
            return how
    return "hand"


def _reader_file(fact: Fact[Any]) -> str | None:
    file = getattr(sys.modules.get(fact.read.__module__), "__file__", None)
    if file is None:
        return None
    try:
        return Path(file).resolve().relative_to(paths.REPO_ROOT).as_posix()
    except ValueError:
        return None


def _hand(fact: Fact[Any], node: Node, source: bytes) -> Trace:
    """The function a hand reader is pointed at, drawn with nothing marked."""
    body = None if isinstance(fact.at, WholeFile) else scopes(node, source, None)[0]
    return Trace("hand", body, (), None, _reader_file(fact))


def _holding(trees: list[Canon], start: int, end: int) -> Canon:
    """The tree of ``trees`` holding ``start..end``, else the first."""
    return next((one for one in trees if one.start <= start and end <= one.end), trees[0])


def _shown(value: Any) -> str:
    return f'"{value}"' if isinstance(value, str) else repr(value)


def _given(node: Canon) -> str:
    """What an arm gives: its literal as the record keeps it, else its code."""
    value = node.value
    if node.kind in {"num", "str"} and value is not None:
        return _shown(int(value) if isinstance(value, float) and value.is_integer() else value)
    return text(node)[:40]


def _pieces(reader: Pieces, node: Node, source: bytes) -> Trace:
    trees = scopes_of(node, source, reader.anchor)
    try:
        found = reader.found(trees, source)
    except PieceRefused as error:
        marks = _piece_marks(error.matched)
        body = trees[0]
        if error.near is not None:
            near = error.near
            marks.append(Mark(near.node.start, near.node.end, f"nearest candidate, {near.score:.0%} alike", "near"))
            body = _holding(trees, near.node.start, near.node.end)
        return Trace("pieces", body, tuple(marks), str(error))
    except FactNotFound as error:
        return Trace("pieces", trees[0] if trees else None, (), str(error))
    return Trace("pieces", _holding(trees, found[0].node.start, found[0].node.end), tuple(_piece_marks(found)), None)


def _piece_marks(found: list[Found]) -> list[Mark]:
    marks: list[Mark] = []
    for index, one in enumerate(found):
        marks.append(Mark(one.node.start, one.node.end, f"piece {index + 1}", "piece"))
        for name, spans in one.spans.items():
            value = one.values[name]
            listed = isinstance(value, list)
            for at, (start, end) in enumerate(spans):
                shown = value[at] if listed and at < len(value) else value
                marks.append(Mark(start, end, f"{name} = {_shown(shown)}", "hole"))
    return marks


def _chain(reader: Chain, node: Node, source: bytes) -> Trace:
    chain = find_chain(node, source, reader.anchor, reader.holds)
    try:
        read = run_chain(chain, node, source)
        limits = limit_nodes(chain)
    except FactNotFound as error:
        return Trace("chain", chain, (Mark(chain.start, chain.end, "the chain", "chain"),), str(error))
    return Trace("chain", chain, tuple(_chain_marks(chain, read, limits)))


def _chain_marks(chain: Canon, read: ChainRead, limits: list[Canon]) -> list[Mark]:
    steps = {one.below: one.value for one in read.steps}
    last = read.steps[-1]
    top = max((one.below for one in read.steps if one.below is not None), default=None)
    held = f"; from {top:g} up: {_shown(last.value)}" if top is not None else f": {_shown(last.value)}"
    marks = [Mark(chain.start, chain.end, f"chain on {read.reads}{held}", "chain")]
    for limit in limits:
        number = number_value(limit)
        label = f"below {number:g} → {_shown(steps[number])}" if number in steps else f"{number:g} (no step)"
        marks.append(Mark(limit.start, limit.end, label, "step"))
    return marks


def _keyed(reader: Keyed, node: Node, source: bytes) -> Trace:
    chain = find_chain(node, source, reader.anchor, reader.holds)
    try:
        subjects, arms, otherwise = keyed_arms(chain)
    except FactNotFound as error:
        return Trace("keyed", chain, (Mark(chain.start, chain.end, "the chain", "chain"),), str(error))
    reads = ", ".join(text(one) for one in subjects)
    marks = [Mark(chain.start, chain.end, f"keyed on {reads}", "chain")]
    for keys, arm in arms:
        marks.append(Mark(arm.start, arm.end, f"{', '.join(keys)} → {_given(arm)}", "key"))
    marks.append(Mark(otherwise.start, otherwise.end, f"any other → {_given(otherwise)}", "key"))
    return Trace("keyed", chain, tuple(marks))


def _fills(reader: Fills, node: Node, source: bytes) -> Trace:
    trees = scopes_of(node, source, reader.anchor)
    try:
        filled = reader.filled(trees, source)
        arms = reader.arms(trees, source)
    except FactNotFound as error:
        return Trace("fills", trees[0] if trees else None, (), str(error))
    marks = [
        Mark(body.start, body.end, f"{key}: " + ", ".join(f"{mark} = {value}" for mark, value in filled[key].items()), "arm") for key, body in arms if key in filled
    ]
    return Trace("fills", _holding(trees, arms[0][1].start, arms[0][1].end), tuple(marks))
