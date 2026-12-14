"""Where a fact reads its values: the code, and the spans a reader matched.

:func:`trace` reads one fact on one build the way the extract stage does, and
returns the function it reads, the spans it matched with what each gave, and
the refusal where it refused. The app draws the function with the spans
marked; nothing here changes how a fact is read.

A reader written by hand is run inside :func:`core.extract.reading.reading`:
each value of its record is marked on every span a shared helper gave it from
(:func:`core.extract.reading.placed`), and a value several spans gave is marked
on each and said to be ambiguous. A rules fact outlines each branch it
captures. A span is never guessed.

A hand reader whose marks lie in several functions is drawn one function at a
time; :attr:`Trace.functions` lists them.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

from pydantic import BaseModel
from tree_sitter import Node, Tree

from idleonwikibot import paths
from idleonwikibot.core.extract.facts import (
    Fact,
    FactNotFound,
    Reader,
    WholeFile,
    pointed,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import Definition
from idleonwikibot.core.extract.reading import KEY, Placed, placed, reading
from idleonwikibot.core.extract.rule_expressions import RulesRead
from idleonwikibot.core.logic.canonical import Canon, number_value, text
from idleonwikibot.facts.shapes.anchors import LARGEST, canonical_of, scope_of, scopes
from idleonwikibot.facts.shapes.branches import PerBranch
from idleonwikibot.facts.shapes.chain import (
    Chain,
    ChainRead,
    find_chain,
    limit_nodes,
    run_chain,
)
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.facts.shapes.join import InBlock, InBranch, Join
from idleonwikibot.facts.shapes.pieces import Found, PieceRefused, Pieces, scopes_of
from idleonwikibot.facts.shapes.run import Run
from idleonwikibot.facts.shapes.site_rules import SiteRulesRead
from idleonwikibot.facts.shapes.variants import Variants

#: The kinds of mark: a piece's whole match, a hole, a chain, one of its
#: thresholds or keys, a fill's arm, the nearest code of a refusal, a rule's
#: branch, and a hand reader's value -- ``maybe`` where several spans gave it.
KINDS = ("piece", "hole", "chain", "step", "key", "arm", "near", "rule", "value", "maybe")

#: The most values one mark's label names before it counts the rest.
NAMED = 3


@dataclass(frozen=True, slots=True)
class Mark:
    """A span of the bundle and what it was read as."""

    start: int
    end: int
    label: str
    kind: str


@dataclass(frozen=True, slots=True)
class Function:
    """A function holding marks, as the picker lists it."""

    start: int
    end: int
    #: What the code calls it: the key, property or variable it is assigned to.
    name: str
    marks: int


@dataclass(frozen=True, slots=True)
class Trace:
    """One fact on one build."""

    #: ``pieces``, ``chain``, ``fills``, ``rules``, ``collect``, ``branches``,
    #: ``join``, ``run`` or ``hand``.
    how: str
    #: The function drawn, None where there is none to draw.
    body: Canon | None
    #: The marks in the function drawn.
    marks: tuple[Mark, ...]
    #: Why the build gave no value; None where it did.
    refused: str | None = None
    #: A hand reader's file, relative to the repository.
    reader: str | None = None
    #: Every function holding one of a hand reader's marks, in bundle order.
    functions: tuple[Function, ...] = ()
    #: The paths of a hand reader's values with no span: no shared helper gave them.
    unplaced: tuple[str, ...] = ()
    #: How many values a hand reader's record holds, its mappings' keys not counted.
    values: int = 0


def trace(
    fact: Fact[BaseModel], tree: Tree, source: bytes, definitions: list[Definition] | None, at: int | None = None
) -> Trace:
    """``fact`` read on the build ``tree``.

    ``definitions`` is the build's function definitions, or None for a fact read
    from the whole bundle. ``at`` is the start of the function to draw where a
    hand reader's marks lie in several; the first is drawn otherwise.
    """
    try:
        node = pointed(tree, source, fact.at, definitions)
    except FactNotFound as error:
        return Trace(_how(fact), None, (), str(error), _reader_file(fact))
    reader = fact.read
    if isinstance(reader, Variants):
        # The shape that reads; where none does, the newest, against which a
        # new build's change is told.
        shapes = reader.shapes
        try:
            reader = shapes[reader.first(node, source)[0]]
        except FactNotFound:
            reader = shapes[0]
    try:
        if isinstance(reader, Pieces):
            return _pieces(reader, node, source)
        if isinstance(reader, Chain):
            return _chain(reader, node, source)
        if isinstance(reader, Fills):
            return _fills(reader, node, source)
        if isinstance(reader, RulesRead):
            return _rules(reader, node, source)
    except FactNotFound as error:
        return Trace(_how(fact), None, (), str(error))
    return _spread(fact, tree, node, source, at)


#: Each kind of reader, by what the trace calls it; any other reader is ``hand``.
HOW: tuple[tuple[str, type], ...] = (
    ("pieces", Pieces), ("chain", Chain), ("fills", Fills), ("rules", RulesRead), ("collect", Collect),
    ("branches", PerBranch), ("join", Join), ("run", Run), ("variants", Variants), ("sites", SiteRulesRead),
)


def _how(fact: Fact[BaseModel]) -> str:
    return next((how for how, kind in HOW if isinstance(fact.read, kind)), "hand")


def _reader_file(fact: Fact[BaseModel]) -> str | None:
    file = getattr(sys.modules.get(fact.read.__module__), "__file__", None)
    if file is None:
        return None
    try:
        return Path(file).resolve().relative_to(paths.REPO_ROOT).as_posix()
    except ValueError:
        return None


def _spread(fact: Fact[BaseModel], tree: Tree, node: Node, source: bytes, at: int | None) -> Trace:
    """A reader whose marks may lie in many functions, run on ``node``: a
    shape's matches and each value a shared helper gave, and the function
    holding the marks that starts at ``at`` drawn, else the first."""
    pointed_at = None if isinstance(fact.at, WholeFile) else node
    how = _how(fact)
    refused = None
    marks: list[Mark] = []
    with reading() as read:
        try:
            record = fact.read(node, source)
            marks = _shape_marks(fact.read, node, source)
        except FactNotFound as error:
            record, refused = None, str(error)
    found = placed(record, read.logged) if record is not None else []
    marks.extend(_value_marks(found))
    # A mapping's keys are marked where a helper gave them, but are not counted:
    # most are the record's own field names.
    # A shape's values are its holes, marked as such; only a hand reader's are counted.
    values = [one for one in found if not one.path.endswith(KEY)] if how == "hand" else []
    unplaced = tuple(one.path for one in values if not one.spans)
    held = _functions(tree.root_node, pointed_at, marks, source)
    shown = next((one for one in held if one[0].start == at), held[0] if held else None)
    if shown is None:
        body = None if pointed_at is None else scopes(pointed_at, source, None)[0]
        return Trace(how, body, (), refused, _reader_file(fact), (), unplaced, len(values))
    scope = shown[1]
    inside = tuple(one for one in marks if scope.start_byte <= one.start and one.end <= scope.end_byte)
    return Trace(
        how, canonical_of(scope), inside, refused, _reader_file(fact),
        tuple(one for one, _scope in held), unplaced, len(values),
    )


def _shape_marks(reader: Reader, node: Node, source: bytes) -> list[Mark]:
    """What a shape matched, as marks; none for a reader written by hand, whose
    values the reading context places.

    Raises:
        FactNotFound: Where the shape refuses.
    """
    if isinstance(reader, Pieces | Chain | Fills | RulesRead):
        if isinstance(reader, Pieces):
            traced = _pieces(reader, node, source)
        elif isinstance(reader, Chain):
            traced = _chain(reader, node, source)
        elif isinstance(reader, Fills):
            traced = _fills(reader, node, source)
        else:
            traced = _rules(reader, node, source)
        if traced.refused is not None:
            raise FactNotFound(traced.refused)
        return list(traced.marks)
    if isinstance(reader, Collect):
        return _collect_marks(reader, node, source)
    if isinstance(reader, PerBranch):
        return _branch_marks(reader, node, source)
    if isinstance(reader, Run):
        code, _inputs = reader.code.code(node, source)
        count = len(reader.outcomes(node, source))
        return [Mark(code.start_byte, code.end_byte, f"{reader.code.key}: a formula, run for {count} inputs", "rule")]
    if isinstance(reader, Variants):
        return _shape_marks(reader.shapes[reader.first(node, source)[0]], node, source)
    if isinstance(reader, Join):
        marks: list[Mark] = []
        for name, part in reader.parts.items():
            inner, read = (part.body(node, source), part.read) if isinstance(part, InBlock | InBranch) else (node, part)
            marks.extend(Mark(one.start, one.end, f"{name}: {one.label}", one.kind) for one in _shape_marks(read, inner, source))
        return marks
    return []


def _collect_marks(reader: Collect, node: Node, source: bytes) -> list[Mark]:
    marks: list[Mark] = []
    for one in reader.entries(node, source):
        where = "" if one.group is None else f"{one.group}: "
        marks.append(Mark(one.found.node.start, one.found.node.end, f"{where}a match", "piece"))
        for name, spans in one.found.spans.items():
            marks.extend(Mark(start, end, f"{where}{name} = {_shown(one.found.values[name])}", "hole") for start, end in spans)
    return marks


def _branch_marks(reader: PerBranch, node: Node, source: bytes) -> list[Mark]:
    read = reader.read(node, source)
    marks: list[Mark] = []
    if not reader.dispatch:
        chain = reader.chain(node, source)
        marks.append(Mark(chain.start, chain.end, f"keyed on {', '.join(read.reads)}", "chain"))
    # Keys an arm shares (``2==t||3==t``) are one mark.
    shared: dict[tuple[int, int], list[str]] = {}
    for key, arm in read.code.items():
        shared.setdefault((arm.start, arm.end), []).append(key)
    for (start, end), keys in shared.items():
        value = read.keys[keys[0]] if keys[0] else read.otherwise
        named = ", ".join(key or "any other" for key in keys)
        marks.append(Mark(start, end, f"{named} → {_shown(value)[:60]}", "key"))
    return marks


def _value_marks(found: list[Placed]) -> list[Mark]:
    """A mark per span, naming the values it gave: ``maybe`` where one of them
    was given by another span too."""
    by_span: dict[tuple[int, int], list[Placed]] = {}
    for one in found:
        for span in one.spans:
            by_span.setdefault(span, []).append(one)
    marks: list[Mark] = []
    for (start, end), given in sorted(by_span.items()):
        named = ", ".join(f"{one.path} = {_shown(one.value)}" for one in given[:NAMED])
        more = f" and {len(given) - NAMED} more" if len(given) > NAMED else ""
        kind = "maybe" if any(len(one.spans) > 1 for one in given) else "value"
        marks.append(Mark(start, end, named + more, kind))
    return marks


def _functions(
    root: Node, pointed_at: Node | None, marks: list[Mark], source: bytes
) -> list[tuple[Function, Node]]:
    """Each function holding a mark, in bundle order, with its node: the block a
    reader is pointed at for the marks inside it, else the innermost function
    no larger than :data:`~facts.shapes.anchors.LARGEST`. A mark in no such
    function is in none."""
    counted: dict[tuple[int, int], tuple[Node, int]] = {}
    for mark in marks:
        if pointed_at is not None and pointed_at.start_byte <= mark.start and mark.end <= pointed_at.end_byte:
            scope = pointed_at
        else:
            inner = root.descendant_for_byte_range(mark.start, mark.end)
            scope = scope_of(inner, root) if inner is not None else root
            if scope == root or scope.end_byte - scope.start_byte > LARGEST:
                continue
        span = (scope.start_byte, scope.end_byte)
        held = counted.get(span)
        counted[span] = (scope, 1 if held is None else held[1] + 1)
    return [
        (Function(span[0], span[1], _function_name(scope, source), count), scope)
        for span, (scope, count) in sorted(counted.items())
    ]


def _function_name(scope: Node, source: bytes) -> str:
    """The name ``scope`` declares, or the key, property or variable it is
    assigned to; else where it starts."""
    named = scope.child_by_field_name("name")
    owner = scope.parent
    if named is None and owner is not None:
        field = {"pair": "key", "assignment_expression": "left", "variable_declarator": "name"}.get(owner.type)
        named = owner.child_by_field_name(field) if field else None
    if named is None:
        return f"the function at byte {scope.start_byte}"
    return source[named.start_byte : named.end_byte].decode("utf-8", "replace")[-80:]


def _rules(reader: RulesRead, node: Node, source: bytes) -> Trace:
    """Each branch a rules fact captures outlined: its formula is run as code."""
    marks: list[Mark] = []
    for branch in reader.branches(node, source):
        for one in branch.prelude:
            marks.append(Mark(one.start_byte, one.end_byte, f"{branch.key}: runs before the formula", "rule"))
        body = branch.body
        marks.append(Mark(body.start_byte, body.end_byte, f"{branch.key}: a formula, run as code", "rule"))
    return Trace("rules", scopes(node, source, None)[0], tuple(marks))


def _holding(trees: list[Canon], start: int, end: int) -> Canon:
    """The tree of ``trees`` holding ``start..end``, else the first."""
    return next((one for one in trees if one.start <= start and end <= one.end), trees[0])


def _shown(value: Json) -> str:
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
            for at, (start, end) in enumerate(spans):
                shown = value[at] if isinstance(value, list) and at < len(value) else value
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
