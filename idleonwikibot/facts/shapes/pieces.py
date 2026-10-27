"""The pieces shape: small patterns near an anchor, with named, typed holes.

``Pieces`` is a fact's reader (it is called with the pointed node and the
bundle, as every reader is), so a fact declared with a shape is the same
:class:`~core.extract.facts.Fact` as one with a hand-written reader.

**Each piece must match exactly once, and every hole in it must read.** A piece
that matches nowhere refuses with the candidate that came closest and the
holes it lacks; one that matches twice refuses with both places and the holes
whose values differ. A changed term costs the hole that held it, never the
fact's other pieces' reasons.

Two pieces say otherwise, and say it in the declaration:

- :class:`Each` matches one or more times and reads each hole as a list, in
  the code's order: a list the game writes as repeated code
  (``119==e?JewelDesc[...]:``, one test per jewel);
- :class:`Same` matches one or more times where every match reads the same
  values: one formula the game copies into two handlers.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.reading import log
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Anchor, Screen, scopes, screens
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType
from idleonwikibot.facts.shapes.pattern import (
    Binding,
    Near,
    holes_in,
    lone_term,
    matches,
    nearest,
    one_reading,
    pattern,
)
from idleonwikibot.facts.shapes.record import Layout, Rows, assembled
from idleonwikibot.facts.shapes.scratch import resolved

#: Kinds that are a run of statements or sequenced values, matched alike.
RUNS = frozenset({"block", "seq"})


@dataclass(frozen=True, slots=True)
class Found:
    """One piece's match: where it is and what its holes read."""

    node: Canon
    values: dict[str, Any]
    #: Each hole's code as ``(start, end)`` byte spans of the bundle: one for a
    #: hole read once, one per match for an :class:`Each` piece.
    spans: dict[str, tuple[tuple[int, int], ...]] = field(default_factory=dict)


class PieceRefused(FactNotFound):
    """A piece that matches nowhere, with the candidate that came closest."""

    def __init__(self, message: str, near: Near | None = None) -> None:
        super().__init__(message)
        #: The nearest code, or None where nothing is even of the piece's kind.
        self.near = near
        #: The pieces before this one, which matched.
        self.matched: list[Found] = []


@dataclass(frozen=True, slots=True)
class Each:
    """A piece matched ``least`` times or more: each hole is the list of its
    values. ``least=0`` is a form the code may or may not write.

    **Completeness.** A piece that matches the arms it can and skips one whose
    code changed returns a short list and refuses nothing. ``arms`` names a hole
    holding each arm's index: its values must be every whole number from 0 to
    the highest, each once, so a missing arm refuses. ``count`` names a hole an
    earlier piece read whose value (or its length) is how many arms there are:
    an earlier :class:`Each` that matches every arm counts those a stricter one reads.

    **Rows.** ``into`` gives the matches as one value of that name, a list of
    rows ``{hole: value}`` in the code's order; with ``keyed``, a mapping from
    that hole's value to the row's other hole (or the rest of the row), where
    matches of one key must read the same.
    """

    pattern: str
    least: int = 1
    arms: str | None = None
    count: str | None = None
    into: str | None = None
    keyed: str | None = None
    #: A one-hole piece's values once each, from least to most.
    distinct: bool = False
    #: Holes of ``into``'s rows whose mapping (a :class:`~facts.shapes.composite.OneOf`'s)
    #: is laid into the row.
    spread: tuple[str, ...] = ()
    #: With ``keyed``: a key matched again keeps its first match, and the keys
    #: matched again are listed under this name.
    repeated: str | None = None


@dataclass(frozen=True, slots=True)
class Same:
    """A piece matched one or more times, every match alike in the holes ``alike`` names (all where None)."""

    pattern: str
    alike: tuple[str, ...] | None = None


#: One piece of a shape.
type Piece = str | Each | Same

#: Where a shape looks: one anchor, several together, a screen, or the node
#: the fact is pointed at.
type Scope = Anchor | tuple[Anchor, ...] | Screen | None


def piece_pattern(piece: Piece) -> str:
    return piece if isinstance(piece, str) else piece.pattern


@dataclass(frozen=True, eq=False)
class Pieces:
    """Patterns read near an anchor, as one record.

    Compared and hashed as itself, as a reader function is: a fact holding it
    is a key in the published repositories' cache.

    Raises:
        ValueError: At declaration, if a hole has no type or a type no hole.
    """

    pieces: tuple[Piece, ...]
    holes: Mapping[str, HoleType]
    #: Where to look: one anchor, or several whose scopes are searched
    #: together; None looks in the node the fact is pointed at.
    anchor: Scope = None
    #: The record from the holes' values, given in the order ``holes`` lists
    #: them; None is the values themselves.
    record: Callable[[dict[str, Any]], Record] | None = field(default=None)
    #: Holes read to confirm the code, and left out of the record.
    checks: tuple[str, ...] = ()
    #: Holes gathered under one name (:mod:`facts.shapes.record`).
    layout: Layout = field(default_factory=dict)
    #: Pairs of holes the code must give one value; the second is left out.
    agree: tuple[tuple[str, str], ...] = ()
    #: Pairs of list holes the code must give as many entries (:mod:`facts.shapes.record`).
    as_long: tuple[tuple[str, str], ...] = ()
    #: Holes whose mapping is laid into the record (:mod:`facts.shapes.record`).
    spread: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        named = [name for piece in self.pieces for name in holes_in(pattern(piece_pattern(piece)))]
        untyped = sorted(set(named) - set(self.holes))
        unused = sorted(set(self.holes) - set(named))
        if untyped or unused:
            raise ValueError(f"holes without a type: {untyped}; types without a hole: {unused}")
        named_here = {*self.checks, *(m for members in self.layout.values() for m in members), *(n for pair in (*self.agree, *self.as_long) for n in pair)}
        if named_here - set(self.holes):
            raise ValueError(f"checks, layout, agree or as_long name {sorted(named_here - set(self.holes))}, which are not holes")
        for piece in self.pieces:
            if isinstance(piece, Each) and piece.arms is not None and piece.arms not in holes_in(pattern(piece.pattern)):
                raise ValueError(f"arms names {piece.arms}, which is not a hole of {piece.pattern!r}")
            if isinstance(piece, Each) and piece.count is not None and piece.count not in self.holes:
                raise ValueError(f"count names {piece.count}, which is not a hole")
            if isinstance(piece, Each) and piece.keyed is not None and (
                piece.into is None or piece.keyed not in holes_in(pattern(piece.pattern))
            ):
                raise ValueError(f"keyed names {piece.keyed}: it must be a hole of {piece.pattern!r}, with into")
            if isinstance(piece, Each) and piece.distinct and len(holes_in(pattern(piece.pattern))) != 1:
                raise ValueError(f"distinct reads a one-hole piece, not {piece.pattern!r}")

    def __call__(self, node: Node, source: bytes) -> Record:
        with one_reading():
            values = self.values(scopes_of(node, source, self.anchor), source, node)
        return self.record(values) if self.record is not None else values

    def values(self, trees: list[Canon], source: bytes = b"", root: Node | None = None) -> dict[str, Any]:
        """Every hole's value, read from the scopes' canonical trees; an
        :class:`Each` with ``into`` as its rows. ``root`` is the bundle's tree,
        which a :class:`~facts.shapes.scratch.Pushed` hole reads its push in.

        Raises:
            FactNotFound: If the anchor is absent, or a piece does not match
                exactly once.
        """
        values: dict[str, Any] = {}
        for found in self.found(trees, source, root):
            for name, value in resolved(found.values, found.spans, self.holes, source, root).items():
                # A hole two pieces name is one value read twice: the screen
                # that shows a rule must show the rule's own numbers.
                if name in values and values[name] != value:
                    raise FactNotFound(f"hole {name} reads {values[name]!r} in one piece and {value!r} in another")
                values[name] = value
        return self._assembled(values)

    def _assembled(self, values: dict[str, Any]) -> dict[str, Any]:
        rows = [
            # A row's holes in the order ``holes`` declares them, as the record's are.
            Rows(tuple(name for name in self.holes if name in holes_in(pattern(piece.pattern))), piece.into or piece.pattern, piece.keyed, piece.distinct, piece.spread, piece.repeated)
            for piece in self.pieces if isinstance(piece, Each) and (piece.into is not None or piece.distinct)
        ]
        rows = [one if not one.distinct else Rows(one.names, one.names[0], distinct=True) for one in rows]
        return assembled(values, self.holes, rows, self.checks, self.layout, self.agree, self.as_long, self.spread)

    def found(self, trees: list[Canon], source: bytes = b"", root: Node | None = None) -> list[Found]:
        """Each piece's one match, in order.

        Raises:
            FactNotFound: As :meth:`values`.
        """
        if not trees:
            where = "no behaviour of this build" if isinstance(self.anchor, Screen) else "no function of this build"
            raise FactNotFound(f"{self.anchor} is in {where}")
        found: list[Found] = []
        known: dict[str, Any] = {}
        # What earlier Each pieces read, which a later one's count may name.
        counted: dict[str, Any] = {}
        for index, piece in enumerate(self.pieces):
            try:
                one = read_piece(piece, self.holes, trees, index, source, known, root, counted)
            except PieceRefused as error:
                error.matched = found
                raise
            (counted if isinstance(piece, Each) else known).update(one.values)
            found.append(one)
        return found


def scopes_of(node: Node, source: bytes, anchor: Scope) -> list[Canon]:
    """The scopes of one anchor, or of several together, each once; of a
    :class:`~facts.shapes.anchors.Screen`, each behaviour it names."""
    if isinstance(anchor, Screen):
        return screens(node, source, anchor)
    if not isinstance(anchor, tuple):
        return scopes(node, source, anchor)
    held: dict[tuple[int, int], Canon] = {}
    for one in anchor:
        for tree in scopes(node, source, one):
            held.setdefault((tree.start, tree.end), tree)
    outer = [span for span in held if not any(o != span and o[0] <= span[0] and span[1] <= o[1] for o in held)]
    return [held[key] for key in sorted(outer)]


def read_piece(
    piece: Piece,
    holes: Mapping[str, HoleType],
    trees: list[Canon],
    index: int = 0,
    source: bytes = b"",
    known: Mapping[str, Any] | None = None,
    root: Node | None = None,
    counted: Mapping[str, Any] | None = None,
) -> Found:
    """The one match of ``piece`` in ``trees``; for :class:`Each`, every match.
    A match whose holes disagree with ``known`` -- what earlier pieces read
    into holes of the same name -- is not a match.

    Raises:
        FactNotFound: If it matches no node, or more than one where it may not,
            naming the holes.
    """
    p = pattern(piece_pattern(piece))
    found, refused = candidates(p, holes, trees, source, root)
    if known and not isinstance(piece, Each):
        # A hole an earlier piece read is that code here too.
        found = [one for one in found if all(one.values[k] == v for k, v in known.items() if k in one.values)]
    found.sort(key=lambda one: one.node.start)
    if isinstance(piece, Each) and len(found) >= piece.least:
        listed = holes_in(p)
        # A piece that may match nowhere is found, as no values, at its scope.
        where = found[0].node if found else trees[0]
        each = Found(
            where,
            {name: [one.values[name] for one in found] for name in listed},
            {name: tuple(span for one in found for span in one.spans[name]) for name in listed},
        )
        _complete(piece, each.values, {**(counted or {}), **(known or {})}, index)
        return each
    if isinstance(piece, Same) and found and len({repr([one.values[k] for k in piece.alike or one.values]) for one in found}) == 1:
        return found[0]
    if len(found) == 1 and not isinstance(piece, Each):
        return found[0]
    names = ", ".join(holes_in(p)) or "none"
    label = f"piece {index + 1} (holes: {names})"
    if isinstance(piece, Each) and found:
        raise FactNotFound(f"{label} matches {len(found)} times, fewer than {piece.least}")
    if len(found) > 1:
        raise FactNotFound(f"{label} matches {len(found)} times, at bytes "
                           f"{', '.join(str(one.node.start) for one in found)}{_differing(found)}")
    if refused:
        raise FactNotFound(f"{label} matches only where {refused[0]}")
    near = nearest(p, trees)
    if near is None:
        raise PieceRefused(f"{label} matches nothing, and nothing is even a {p.kind}")
    missed = ", ".join(near.holes_missed()) or "none"
    raise PieceRefused(
        f"{label} matches nothing; holes not found: {missed}; nearest at byte {near.node.start} "
        f"({near.score:.0%} alike): `{text(near.node)[:160]}`; differs: {near.describe()}",
        near,
    )


def _complete(piece: Each, values: Mapping[str, list[Any]], known: Mapping[str, Any], index: int) -> None:
    """Refuse an :class:`Each` that matched fewer arms than the code holds.

    Raises:
        FactNotFound: Naming the arms missing, or the count against the matches.
    """
    label = f"piece {index + 1}"
    if piece.arms is not None:
        held = values[piece.arms]
        wanted = list(range(max(held) + 1)) if held else []
        if sorted(held) != wanted:
            missing = sorted(set(wanted) - set(held))
            raise FactNotFound(f"{label} reads arms {sorted(held)}: missing {missing}, or one read twice")
    if piece.count is not None:
        given = known[piece.count]
        expected = len(given) if isinstance(given, list | tuple | str | dict) else int(given)
        matched = len(next(iter(values.values()), []))
        if matched != expected:
            raise FactNotFound(f"{label} matches {matched} arms; {piece.count} says {expected}")


def candidates(
    p: Canon, holes: Mapping[str, HoleType], trees: list[Canon], source: bytes = b"", root: Node | None = None
) -> tuple[list[Found], list[str]]:
    """Every match of ``p`` whose holes read, and why each other match did not."""
    found: dict[tuple[int, int, tuple[tuple[str, bytes], ...]], Found] = {}
    refused: list[str] = []
    lone = lone_term(p)
    for tree in trees:
        # `x + $$$` matches a sum holding x, or x alone; x inside that sum is
        # the sum's match, not a second one.
        operands = (
            {id(child) for one in tree.walk() if one.kind == p.kind and one.label == p.label for child in one.children}
            if lone is not None else set()
        )
        for node in tree.walk():
            if id(node) in operands:
                continue
            alone = lone is not None and not (node.kind == p.kind and node.label == p.label)
            if node.kind != p.kind and not (node.kind in RUNS and p.kind in RUNS) and not alone:
                continue
            for binding in matches(p, node):
                try:
                    values = read_holes(binding, holes, source, root)
                except HoleRefused as error:
                    refused.append(str(error))
                    continue
                key = (node.start, node.end, tuple(sorted((k, v.digest) for k, v in binding.items())))
                spans: dict[str, tuple[tuple[int, int], ...]] = {name: ((one.start, one.end),) for name, one in binding.items()}
                found.setdefault(key, Found(node, values, spans))
    return list(found.values()), refused


def read_holes(
    binding: Binding, holes: Mapping[str, HoleType], source: bytes = b"", root: Node | None = None
) -> dict[str, Any]:
    """Each hole's value from the code it matched; a hole that reads the code as
    written (:class:`~facts.shapes.holes.Raw`, :class:`~facts.shapes.written.Formula`)
    is given the bundle, and one that reads the code around it
    (:class:`~facts.shapes.scratch.Pushes`) the bundle's tree.

    Raises:
        HoleRefused: If a hole's code is not its type, naming the hole.
    """
    values: dict[str, Any] = {}
    for name, node in binding.items():
        try:
            hole = holes[name]
            around = getattr(hole, "read_in", None)
            reading = getattr(hole, "read_from", None)
            if around is not None:
                if root is None:
                    raise HoleRefused("code around it, and no bundle tree was given")
                values[name] = around(node, source, root)
            else:
                values[name] = reading(node, source) if reading is not None else hole.read(node)
        except HoleRefused as error:
            raise HoleRefused(f"hole {name} holds {error}") from error
    for name, node in binding.items():
        log(node, values[name])
    return values


def _differing(found: list[Found]) -> str:
    names = sorted({name for one in found for name in one.values})
    differing = [name for name in names if len({repr(one.values.get(name)) for one in found}) > 1]
    if not differing:
        return "; the holes read the same values at each"
    return "; holes differing: " + ", ".join(
        f"{name} ({' / '.join(repr(one.values.get(name)) for one in found)})" for name in differing
    )
