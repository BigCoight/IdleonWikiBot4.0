"""Holes that read code inside the hole's code: every match of a pattern, as
rows, and one code read several ways.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator, Mapping
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import behaviour_prototypes
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.pass_memos import PROTOTYPES
from idleonwikibot.core.logic.canonical import Canon, and_parts, text
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType
from idleonwikibot.facts.shapes.pattern import Binding, hold, matches, pattern
from idleonwikibot.facts.shapes.values import decimal, number, table

#: The bundle's tree the current reading is in; None outside one.
_ROOT: ContextVar[Node | None] = ContextVar("bundle_root", default=None)


@contextmanager
def in_bundle(node: Node) -> Iterator[None]:
    """A reading of the bundle ``node`` is in: a hole read in it, however deeply
    another hole holds it, reads the code around it in the bundle's tree."""
    root = node
    while root.parent is not None:
        root = root.parent
    token = _ROOT.set(root)
    try:
        yield
    finally:
        _ROOT.reset(token)


def read_hole(hole: HoleType, node: Canon, source: bytes, root: Node | None = None) -> Json:
    """What ``hole`` reads in ``node``: given the bundle's tree (``root``, or the
    reading's) where it reads the code around it, the bundle where it reads the
    code as written."""
    around, reading = getattr(hole, "read_in", None), getattr(hole, "read_from", None)
    if around is not None:
        root = root if root is not None else _ROOT.get()
        if root is None:
            raise HoleRefused("code around it, and no bundle tree was given")
        found: Json = around(node, source, root)
        return found
    if reading is not None:
        read: Json = reading(node, source)
        return read
    return hole.read(node)


class Around:
    """A hole that reads the code around it (``read_in``), which the code alone cannot give."""

    __slots__ = ()

    def read(self, node: Canon) -> Json:
        raise HoleRefused(f"`{text(node)[:60]}` is read in the bundle's tree")

    def describe(self) -> str:
        return "the code around it"


def laid_out(values: Mapping[str, Json], spread: tuple[str, ...]) -> dict[str, Json]:
    """``values`` in order, the mapping each name in ``spread`` holds laid in its place."""
    laid: dict[str, Json] = {}
    for name, read in values.items():
        if name in spread:
            laid.update(table(read))
        else:
            laid[name] = read
    return laid


#: A reader of the extraction library: ``reader(code, behaviour, source)``.
type Reader = Callable[[Node, Node, bytes], Json]

#: A test a match is guarded by: its pattern, and its holes' types.
type Test = tuple[str, Mapping[str, HoleType]]


def guard_values(
    at: Node, source: bytes, tests: tuple[Test, ...] = (), optional: tuple[Test, ...] = (),
    gathered: tuple[Test, ...] = (),
) -> dict[str, Json] | None:
    """The holes the tests read in the guards of ``at`` (each guard whole, then
    its ``&&`` parts, the nearest guard first): each of ``tests`` from the first
    guard it reads, None where one reads no guard; each of ``optional`` the
    same, its holes None where none; each of ``gathered`` from every guard it
    reads, as lists."""
    # Imported here: the collection shape reads pieces, which read these holes.
    from idleonwikibot.facts.shapes.anchors import canonical_of
    from idleonwikibot.facts.shapes.collect import guarded_by
    from idleonwikibot.facts.shapes.links import read_on

    held: list[Canon] = []
    for one in guarded_by(at, source):
        whole = canonical_of(one)
        held += [whole, *(part for part in and_parts(whole) if part is not whole)]
    found: dict[str, Json] = {}
    for test, holes in (*tests, *optional):
        read = next((read for guard in held if (read := read_on(test, guard, holes)) is not None), None)
        if read is None and (test, holes) in tests:
            return None
        found.update(read if read is not None else dict.fromkeys(holes))
    for test, holes in gathered:
        reads = [read for guard in held if (read := read_on(test, guard, holes)) is not None]
        found.update({name: [read[name] for read in reads] for name in holes})
    return found


@dataclass(frozen=True, slots=True)
class Every(Around):
    """The holes of every code inside this code that matches ``pattern`` (or the
    first of several alternatives that does) and whose holes read, as rows in
    the code's order: each row's holes in the order ``holes`` declares them, the
    mapping each hole ``spread`` names laid in; an alternative that names fewer
    holes reads fewer. A local the pattern names is one local across the rows. Fewer than ``least`` rows refuses.

    **Guards.** Each of ``tests`` is a test the match must be guarded by (an
    ``if``, ``&&`` or conditional on the way to it, or a loop's condition,
    nearest first), its holes read there; one of ``optional`` reads its holes as
    None where nothing guards the match with it.

    **Shared.** The holes ``shared`` names must read alike in every row: they
    are read once, beside the rows under ``into``.

    **Flat.** With ``flat``, rows of one hole are read as that hole's values;
    with ``distinct``, a row read again is left out.

    **Covers.** ``covers`` is a pattern and one of its holes: wherever it
    matches, that hole's code must be a hole of some row, so a piece of the
    list that no row reads refuses rather than being left out.
    """

    pattern: str | tuple[str, ...]
    holes: Mapping[str, HoleType]
    spread: tuple[str, ...] = ()
    least: int = 1
    tests: tuple[Test, ...] = ()
    optional: tuple[Test, ...] = ()
    shared: tuple[str, ...] = ()
    into: str = "rows"
    covers: tuple[str, str] | None = None
    flat: bool = False
    distinct: bool = False
    #: The one row, read once or more alike: other rows refuse.
    one: bool = False
    #: A match whose holes refuse refuses, rather than being no row.
    strict: bool = False
    #: The whole match read as one more hole, by its name and type: the tests
    #: guarding it, the code before it.
    whole: tuple[str, HoleType] | None = None

    def read_in(self, node: Canon, source: bytes, root: Node) -> Json:
        wanted = [pattern(one) for one in ((self.pattern,) if isinstance(self.pattern, str) else self.pattern)]
        # A comma sequence matches a value pattern by its last value, which is
        # matched where it stands: read there only, once and in its place.
        read: list[tuple[dict[str, Json], Binding]] = [
            found for one in sorted(node.walk(), key=lambda one: (one.start, -one.end))
            if one.kind != "seq" or any(want.kind == "seq" for want in wanted)
            for found in self._rows(wanted, one, source, root)
        ]
        rows: list[Json] = [row for row, _binding in read]
        if self.distinct:
            rows = [row for at, row in enumerate(rows) if row not in rows[:at]]
        if self.flat:
            rows = [value for row in rows for value in table(row).values()]
        if self.one:
            once = [row for at, row in enumerate(rows) if row not in rows[:at]]
            if len(once) != 1:
                raise HoleRefused(f"`{text(node)[:60]}` holds {len(once)} ways of {self.describe()}, wanted one")
            return once[0]
        if self.covers is not None:
            self._covered(node, {(code.start, code.end) for _row, binding in read for code in binding.values()})
        if len(rows) < self.least:
            raise HoleRefused(f"`{text(node)[:60]}` holds {len(rows)} of {self.describe()}, fewer than {self.least}")
        if not self.shared:
            return rows
        maps = [table(row) for row in rows]
        alike = {repr([row[name] for name in self.shared]) for row in maps}
        if len(alike) > 1:
            raise HoleRefused(f"the rows read {', '.join(self.shared)} {len(alike)} ways")
        first: dict[str, Json] = maps[0] if maps else dict.fromkeys(self.shared)
        return {**{name: first[name] for name in self.shared},
                self.into: [{k: v for k, v in row.items() if k not in self.shared} for row in maps]}

    def _covered(self, node: Canon, spans: set[tuple[int, int]]) -> None:
        """Refuse a match of ``covers`` whose hole no row reads.

        Raises:
            HoleRefused: Naming the code left out.
        """
        assert self.covers is not None
        wanted, hole = pattern(self.covers[0]), self.covers[1]
        for one in node.walk():
            for binding in matches(wanted, one):
                code = binding[hole]
                if (code.start, code.end) not in spans:
                    raise HoleRefused(f"`{text(code)[:60]}` is read by no row")

    def _rows(
        self, wanted: list[Canon], node: Canon, source: bytes, root: Node
    ) -> list[tuple[dict[str, Json], Binding]]:
        """Every match at ``node`` whose holes read, of the first alternative that has one."""
        for one in wanted:
            rows: list[tuple[dict[str, Json], Binding]] = []
            for binding in matches(one, node):
                try:
                    guarded = self._guarded(binding, source, root)
                    values = {name: guarded[name] if name in guarded else read_hole(self.holes[name], binding[name], source, root)
                              for name in self.holes if name in guarded or name in binding}
                    if self.whole is not None:
                        values[self.whole[0]] = read_hole(self.whole[1], node, source, root)
                except HoleRefused:
                    if self.strict:
                        raise
                    continue
                hold(binding)
                rows.append((laid_out(values, self.spread), binding))
            if rows:
                return rows
        return []

    def _guarded(self, binding: Binding, source: bytes, root: Node) -> dict[str, Json]:
        """The holes the tests read in the guards of the match's code.

        Raises:
            HoleRefused: If a test guards it nowhere.
        """
        if not self.tests and not self.optional:
            return {}
        first = min(binding.values(), key=lambda one: one.start)
        at = root.descendant_for_byte_range(first.start, first.end)
        found = guard_values(at, source, self.tests, self.optional) if at is not None else None
        if found is None:
            raise HoleRefused(f"no guard of `{self.tests[0][0][:40]}`")
        return found

    def describe(self) -> str:
        return f"every {self.pattern if isinstance(self.pattern, str) else self.pattern[0]}"


@dataclass(frozen=True, slots=True)
class Readings(Around):
    """The code read by each of ``holes``, as one mapping in their order, the
    mapping each hole ``spread`` names laid in."""

    holes: Mapping[str, HoleType]
    spread: tuple[str, ...] = ()

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, Json]:
        return laid_out({name: read_hole(hole, node, source, root) for name, hole in self.holes.items()}, self.spread)

    def describe(self) -> str:
        return "the code read as " + ", ".join(self.holes)


@dataclass(frozen=True, slots=True)
class Handed(Around):
    """The hole's code handed, as the bundle's syntax, to ``reader`` -- a reader of
    the extraction library called ``reader(code, behaviour, source)`` with the
    prototype of the behaviour ``behaviour`` names: a reading the shapes do not
    hold, kept where it is."""

    reader: Reader
    behaviour: str

    def read_in(self, node: Canon, source: bytes, root: Node) -> Json:
        # Imported here: the behaviours are read from the bundle's whole tree.
        from idleonwikibot.core.extract.code_literals import behaviour_prototype

        code = root.descendant_for_byte_range(node.start, node.end)
        if code is None:
            raise HoleRefused(f"`{text(node)[:60]}` is in no node of the bundle")
        read: Json = self.reader(code, behaviour_prototype(root, source, self.behaviour), source)
        return read

    def describe(self) -> str:
        return f"code read by {getattr(self.reader, '__name__', 'a reader')}"


@dataclass(frozen=True, slots=True)
class Items(Around):
    """Each item of a run (a block, a sequence, or the code alone) read by
    ``hole``, as a list in order; with ``skip``, an item it refuses is left out."""

    hole: HoleType
    skip: bool = False

    def read_in(self, node: Canon, source: bytes, root: Node) -> list[Json]:
        found: list[Json] = []
        for one in node.children if node.kind in {"block", "seq"} else (node,):
            try:
                found.append(read_hole(self.hole, one, source, root))
            except HoleRefused:
                if not self.skip:
                    raise
        return found

    def describe(self) -> str:
        return f"each item read as {self.hole.describe()}"


@dataclass(frozen=True, slots=True)
class Total(Around):
    """The sum of the numbers ``hole`` reads (a list of them, or one): a count
    the code raises in several places, ``+ 1`` in one and ``+ 2`` in another
    reading 3."""

    hole: HoleType

    def read_in(self, node: Canon, source: bytes, root: Node) -> float:
        read = read_hole(self.hole, node, source, root)
        return float(sum(number(one) for one in read)) if isinstance(read, list) else decimal(read)

    def describe(self) -> str:
        return f"the sum of {self.hole.describe()}"


@dataclass(frozen=True, slots=True)
class NotEmpty(Around):
    """What ``hole`` reads, refused where none of its values holds anything (each
    a zero, an empty list or None): code that pays out, told from code beside
    it that pays nothing."""

    hole: HoleType

    def read_in(self, node: Canon, source: bytes, root: Node) -> Json:
        read = read_hole(self.hole, node, source, root)
        if not any(read.values() if isinstance(read, dict) else [read]):
            raise HoleRefused(f"`{text(node)[:60]}` holds nothing {self.hole.describe()} reads")
        return read

    def describe(self) -> str:
        return f"{self.hole.describe()}, not empty"


def _after(node: Canon, at: int) -> list[Canon]:
    """The largest pieces of ``node`` that start at ``at`` or later, in the code's order."""
    if node.start >= at:
        return [node]
    return [piece for child in node.children if child.end > at for piece in _after(child, at)]


@dataclass(frozen=True, slots=True)
class After(Around):
    """The code after this code in the function holding it, its nested functions
    included, as one block in the code's order (a block: a comma sequence would
    be matched by its last value), read by ``hole``: what the code
    goes on to do with a value it has just worked out (a count stored, then a
    monster created that many times). With ``block``, only the code after it in
    the block holding it."""

    hole: HoleType
    block: bool = False

    def read_in(self, node: Canon, source: bytes, root: Node) -> Json:
        # Imported here: the anchors read holes, which read this module.
        from idleonwikibot.core.logic.canonical import make
        from idleonwikibot.facts.shapes.anchors import canonical_of, scope_of

        at = root.descendant_for_byte_range(node.start, node.end)
        if at is None:
            raise HoleRefused(f"`{text(node)[:60]}` is in no node of the bundle")
        scope = at
        while self.block and scope.parent is not None and scope.type not in {"statement_block", "program"}:
            scope = scope.parent
        later = _after(canonical_of(scope if self.block else scope_of(at, root)), node.end)
        start = later[0].start if later else node.end
        return read_hole(self.hole, make("block", "", tuple(later), start, later[-1].end if later else start), source, root)

    def describe(self) -> str:
        return f"the code after, read as {self.hole.describe()}"


def prototypes_of(root: Node, source: bytes) -> dict[str, Node]:
    """The tree's behaviour prototypes, worked out once per tree while a facts pass is remembering."""
    return PROTOTYPES.remembered(("prototypes", root.start_byte, root.end_byte), lambda: behaviour_prototypes(root, source))

