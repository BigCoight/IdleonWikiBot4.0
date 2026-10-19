"""The fills shape: what a screen writes into a text's marks, place by place.

An upgrade screen draws a text from its list and then fills the text's marks
(``$``, ``{``, ``}``) by a chain of tests on the place it is drawing::

    this._DT1 = "" + CustomLists.h.SushiUPG[ROW][5]                  <- the start
    ...
    engine.contains("2 3 4".split(" "), ROW) && (this._DT1 = engine.replace(this._DT1, "$", V1))
    ROW == 6 && (this._DT1 = engine.replace(this._DT1, "$", V2))
    ROW == 2 ? this._DT1 = engine.replace(this._DT1, "$", V3) : ROW == 4 && (...)

``Fills`` reads that chain from the canonical tree. **The start is a pattern
whose holes are the subjects** -- the terms the chain tests, in the order a
key names them (``Holes2("Fountain_BonTOT", $water, $upgrade)``: the key
``"0:8"`` is water 0, upgrade 8). The arms are read from the statements that
follow the start in its block, at any depth:

- **an arm is a test on the subjects and the code it guards**: ``S == 6 && body``,
  ``S == 6 ? body : ...``, ``if (S == 6) body``, or a membership test
  ``contains("2 3 4".split(" "), S)`` or ``S == 2 || S == 3`` (one key per
  member). A test on two
  subjects at once (``C == 0 && B == 7``) is one arm; a test on one subject
  whose body tests the next is read through it;
- **a mark is filled by the first** ``replace(text, mark, value)`` **in the arm's
  body, in the code's order**: where the body picks between two formattings of
  one number, the first is the one kept;
- **the value is the bundle's own text**, which a repository runs
  (:mod:`core.logic.run_rule`); **where it holds a subject, the subject is
  written as the key's number**, so it runs without knowing where on the
  screen its upgrade was drawn.

- **a subject may say what its test's other branch means**: ``otherwise=(("page", 1),)`` reads the
  code run when ``page == 0`` fails as page 1, for a screen with two pages whose second page is
  written as the else of the first's chain.

**Refused rather than guessed:** a start that matches nowhere (naming the
nearest code); a key two arms fill; and more than one start whose following
code fills the marks. A place the screen does not fill has no entry.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from itertools import product

from tree_sitter import Node

from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Anchor
from idleonwikibot.facts.shapes.pattern import (
    Binding,
    holes_in,
    matches,
    nearest,
    pattern,
)
from idleonwikibot.facts.shapes.pieces import RUNS, scopes_of

#: What a screen fills, by key and then by mark: the value as the bundle writes it.
type Filled = dict[str, dict[str, str]]

#: The calls the compiler wraps a term in that the canonical tree reads through.
WRAPPERS = frozenset({"asNumber", "string"})


def _syntax(written: str) -> Node | None:
    """``written``, one expression, as the syntax tree's node."""
    root = parse(written.encode()).root_node
    statement = root.named_children[0] if len(root.named_children) == 1 else None
    if statement is None or statement.type != "expression_statement" or len(statement.named_children) != 1:
        return None
    node: Node = statement.named_children[0]
    return node


def dollar(filled: Filled) -> Record:
    """``{"dollar": {key: value}}``: the record of a screen that fills ``$``."""
    return {"dollar": {key: marks["$"] for key, marks in filled.items() if "$" in marks}}


@dataclass(frozen=True, slots=True)
class Start:
    """One match of the start: its subjects, and the code that follows it."""

    subjects: tuple[Canon, ...]
    #: The subjects as the bundle writes them, wrappers taken off.
    written: tuple[str, ...]
    #: The block or sequence the start's statement is in, by its span.
    block: tuple[int, int]
    #: The statements after the start's, in that block.
    following: tuple[Canon, ...]


@dataclass(frozen=True, eq=False)
class Fills:
    """A screen's fills, read after its start. Compared and hashed as itself,
    as a reader function is.

    Raises:
        ValueError: At declaration, if the start names no subject.
    """

    start: str
    anchor: Anchor | tuple[Anchor, ...] | None = None
    marks: tuple[str, ...] = ("$",)
    #: The record from what was filled; the default is :func:`dollar`.
    record: Callable[[Filled], Record] = field(default=dollar)
    #: ``(subject, n)``: the code run when a test on the subject fails is read as the subject being ``n``.
    otherwise: tuple[tuple[str, int], ...] = ()

    def __post_init__(self) -> None:
        if not holes_in(pattern(self.start)):
            raise ValueError(f"the start names no subject: {self.start!r}")

    @property
    def subjects(self) -> list[str]:
        return holes_in(pattern(self.start))

    def __call__(self, node: Node, source: bytes) -> Record:
        return self.record(self.filled(scopes_of(node, source, self.anchor), source))

    def filled(self, trees: list[Canon], source: bytes) -> Filled:
        """Every key's marks, in key order.

        Raises:
            FactNotFound: As the module says.
        """
        if not trees:
            raise FactNotFound(f"{self.anchor} is in no function of this build")
        starts = self.starts(trees, source)
        read = [(one, self.read_after(one, source)) for one in starts]
        filling = [(one, found) for one, found in read if found]
        blocks = sorted({one.block for one, _found in filling})
        if len(blocks) > 1:
            # A screen that reads its text twice in one block fills it once,
            # after the first read; two blocks are two screens.
            raise FactNotFound(
                f"starts in {len(blocks)} blocks are followed by fills of {', '.join(self.marks)}, "
                f"at bytes {', '.join(str(start) for start, _end in blocks)}"
            )
        if not filling:
            raise FactNotFound(
                f"no test on {', '.join(self.subjects)} after the start fills {', '.join(self.marks)} "
                f"({len(starts)} start(s) found)"
            )
        found = min(filling, key=lambda one: one[0].following[0].start if one[0].following else 0)[1]
        return dict(sorted(found.items(), key=lambda item: tuple(int(one) for one in item[0].split(":"))))

    def arms(self, trees: list[Canon], source: bytes) -> list[tuple[str, Canon]]:
        """The arm each key is filled in, as ``(key, the code it guards)``, for
        the start :meth:`filled` reads.

        Raises:
            FactNotFound: As :meth:`filled`.
        """
        self.filled(trees, source)
        starts = [one for one in self.starts(trees, source) if self.read_after(one, source)]
        start = min(starts, key=lambda one: one.following[0].start if one.following else 0)
        return [
            (key, body)
            for values, body in _arms(start.following, start.subjects, self.elsewhere())
            if _first_fills(body, self.marks, source)
            for key in _keys(values)
        ]

    def elsewhere(self) -> dict[int, int]:
        """:attr:`otherwise` by the subject's place in a key."""
        names = self.subjects
        return {names.index(name): number for name, number in self.otherwise}

    def following(self, trees: list[Canon], source: bytes) -> list[Canon]:
        """The statements after the start, for a reader of its own: the first
        start's, where every start is in one block.

        Raises:
            FactNotFound: If the start matches nowhere, or in two blocks.
        """
        starts = self.starts(trees, source)
        blocks = sorted({one.block for one in starts})
        if len(blocks) > 1:
            raise FactNotFound(
                f"the start is in {len(blocks)} blocks, at bytes {', '.join(str(start) for start, _end in blocks)}"
            )
        return list(min(starts, key=lambda one: one.following[0].start if one.following else math.inf).following)

    def starts(self, trees: list[Canon], source: bytes) -> list[Start]:
        """Every match of the start that has code after it.

        Raises:
            FactNotFound: If the start matches nowhere, naming the nearest code.
        """
        p = pattern(self.start)
        names = holes_in(p)
        found: list[Start] = []
        for tree in trees:
            for node, block, run in _placed(tree):
                if node.kind != p.kind and not (node.kind in RUNS and p.kind in RUNS):
                    continue
                for binding in matches(p, node):
                    found.append(_start(binding, names, block, run, source))
        if not found:
            near = nearest(p, trees)
            where = (
                f"nearest at byte {near.node.start} ({near.score:.0%} alike): `{text(near.node)[:160]}`; "
                f"differs: {near.describe()}" if near is not None else f"nothing is even a {p.kind}"
            )
            raise FactNotFound(f"the start matches nothing; {where}")
        return found

    def read_after(self, start: Start, source: bytes) -> Filled:
        """The marks the code after ``start`` fills, by key.

        Raises:
            FactNotFound: If two arms fill one key.
        """
        filled: Filled = {}
        for values, body in _arms(start.following, start.subjects, self.elsewhere()):
            marks = _first_fills(body, self.marks, source)
            if not marks:
                continue
            for key in _keys(values):
                if key in filled:
                    raise FactNotFound(f"{', '.join(self.subjects)} {key} is filled twice")
                filled[key] = _numbered(marks, start.written, key)
        return filled


def _placed(tree: Canon) -> Iterator[tuple[Canon, Canon, tuple[Canon, ...]]]:
    """Every node in a statement, with the block holding that statement and the
    statements after it there.

    A statement is a child of a block or a comma sequence; a node in none is
    not yielded.
    """
    stack: list[tuple[Canon, Canon | None, tuple[Canon, ...]]] = [(tree, None, ())]
    while stack:
        node, block, run = stack.pop()
        if block is not None:
            yield node, block, run
        if node.kind in RUNS:
            stack.extend((child, node, node.children[at + 1 :]) for at, child in enumerate(node.children))
        else:
            stack.extend((child, block, run) for child in node.children)


def _start(binding: Binding, names: list[str], block: Canon, run: tuple[Canon, ...], source: bytes) -> Start:
    subjects = tuple(binding[name] for name in names)
    written = tuple(_bare(source[one.start : one.end].decode("utf-8", "replace")) for one in subjects)
    return Start(subjects, written, (block.start, block.end), run)


def _bare(written: str) -> str:
    """A term as the bundle writes it, without the wrappers the tree reads through:
    ``0|x``, ``x|0``, ``c.asNumber(x)``, ``h.string(x)``, ``(x)``."""
    node = _syntax(written)
    code = written.encode()
    while node is not None:
        inner: Node | None = None
        if node.type == "parenthesized_expression" and node.named_children:
            inner = node.named_children[-1]
        elif node.type == "binary_expression":
            left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
            operator = node.child_by_field_name("operator")
            if operator is not None and operator.type == "|" and left is not None and right is not None:
                inner = right if code[left.start_byte : left.end_byte] == b"0" else                     left if code[right.start_byte : right.end_byte] == b"0" else None
        elif node.type == "call_expression":
            function, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
            named = function.child_by_field_name("property") if function is not None and function.type == "member_expression" else None
            if named is not None and code[named.start_byte : named.end_byte].decode() in WRAPPERS \
                    and arguments is not None and len(arguments.named_children) == 1:
                inner = arguments.named_children[0]
        if inner is None:
            return code[node.start_byte : node.end_byte].decode("utf-8", "replace")
        node = inner
    return written


#: A key's values, one tuple of numbers per subject; None is a subject not yet tested.
type Values = tuple[tuple[int, ...] | None, ...]


def _arms(nodes: tuple[Canon, ...], subjects: tuple[Canon, ...],
          otherwise: dict[int, int] | None = None) -> Iterator[tuple[Values, Canon]]:
    """Each arm under ``nodes`` testing every subject, with the body it guards."""
    empty: Values = tuple(None for _one in subjects)
    for node in nodes:
        yield from _arms_in(node, subjects, empty, otherwise or {})


def _arms_in(node: Canon, subjects: tuple[Canon, ...], known: Values,
             otherwise: dict[int, int]) -> Iterator[tuple[Values, Canon]]:
    guarded = _guarded(node)
    if guarded is not None:
        tests, body, rest = guarded
        values = _tested(tests, subjects, known)
        if values is not None:
            if all(one is not None for one in values):
                yield values, body
            else:
                yield from _arms_in(body, subjects, values, otherwise)
            if rest is not None:
                after = tuple((otherwise[at],) if at in otherwise and values[at] != known[at] else one
                              for at, one in enumerate(known))
                yield from _arms_in(rest, subjects, after, otherwise)
            return
    for child in node.children:
        yield from _arms_in(child, subjects, known, otherwise)


def _guarded(node: Canon) -> tuple[tuple[Canon, ...], Canon, Canon | None] | None:
    """``(tests, body, the code run otherwise)`` where ``node`` guards code by a test."""
    if node.kind == "binary" and node.label == "&&" and len(node.children) >= 2:
        return node.children[:-1], node.children[-1], None
    if node.kind in {"ternary", "if"} and len(node.children) >= 2:
        rest = node.children[2] if len(node.children) > 2 else None
        return _conjuncts(node.children[0]), node.children[1], rest
    return None


def _conjuncts(test: Canon) -> tuple[Canon, ...]:
    if test.kind == "binary" and test.label == "&&":
        return test.children
    return (test,)


def _tested(tests: tuple[Canon, ...], subjects: tuple[Canon, ...], known: Values) -> Values | None:
    """``known`` with what ``tests`` test, or None where any test is not one on a subject."""
    values = list(known)
    for test in tests:
        found = _test(test, subjects)
        if found is None:
            return None
        at, numbers = found
        if values[at] is not None:
            return None
        values[at] = numbers
    return tuple(values)


def _test(test: Canon, subjects: tuple[Canon, ...]) -> tuple[int, tuple[int, ...]] | None:
    """``(subject, the numbers it is tested against)`` for ``S == n``,
    ``contains(list, S)``, or either of several of those on one subject; None
    for any other test."""
    digests = [one.digest for one in subjects]
    if test.kind == "binary" and test.label == "||":
        either = [_test(one, subjects) for one in test.children]
        tested = [one for one in either if one is not None]
        if len(tested) != len(either) or len({at for at, _numbers in tested}) != 1:
            return None
        return tested[0][0], tuple(number for _at, numbers in tested for number in numbers)
    if test.kind == "binary" and test.label in {"==", "==="} and len(test.children) == 2:
        for term, number in (test.children, reversed(test.children)):
            if term.digest in digests and _whole(number) is not None:
                return digests.index(term.digest), (_whole(number) or 0,)
    if test.kind == "method" and test.label == "contains" and len(test.children) == 3:
        listed, term = test.children[1], test.children[2]
        numbers = _listed(listed)
        if term.digest in digests and numbers:
            return digests.index(term.digest), numbers
    return None


def _whole(node: Canon) -> int | None:
    if node.kind == "num" and isinstance(node.value, float) and node.value.is_integer():
        return int(node.value)
    if node.kind == "str" and isinstance(node.value, str) and node.value.isdigit():
        return int(node.value)
    return None


def _listed(node: Canon) -> tuple[int, ...]:
    """The numbers of ``"2 3 4".split(" ")`` or ``[2, 3, 4]``; empty for anything else."""
    if node.kind == "method" and node.label == "split" and len(node.children) == 2:
        packed, separator = node.children
        if packed.kind == "str" and separator.kind == "str":
            items = str(packed.value).split(str(separator.value))
            return tuple(int(one) for one in items) if all(one.isdigit() for one in items) else ()
    if node.kind == "array":
        numbers = [_whole(one) for one in node.children]
        return tuple(one for one in numbers if one is not None) if None not in numbers else ()
    return ()


def _keys(values: Values) -> list[str]:
    return [":".join(str(one) for one in key) for key in product(*(one or () for one in values))]


def _first_fills(body: Canon, marks: tuple[str, ...], source: bytes) -> dict[str, str]:
    """Each mark's first fill in ``body``, as the bundle writes its value."""
    fills = sorted(
        (
            one for one in body.walk()
            if one.kind == "method" and one.label == "replace" and len(one.children) == 4
            and one.children[2].kind == "str" and one.children[2].value in marks
        ),
        # By the mark's place: of ``replace(replace(t, "}", a), "{", b)`` the
        # inner fill is written, and runs, first.
        key=lambda one: one.children[2].start,
    )
    found: dict[str, str] = {}
    for one in fills:
        mark, value = str(one.children[2].value), one.children[3]
        found.setdefault(mark, source[value.start : value.end].decode("utf-8", "replace"))
    return found


def _numbered(marks: dict[str, str], written: tuple[str, ...], key: str) -> dict[str, str]:
    """``marks`` with each subject the bundle writes in them replaced by the key's number."""
    numbers = dict(zip(written, key.split(":"), strict=True))
    return {mark: _replaced(value, numbers) for mark, value in marks.items()}


def _replaced(value: str, numbers: dict[str, str]) -> str:
    """``value`` with each code that is a subject, whole, written as its number:
    a subject named ``s`` is not the ``s`` of ``Spelunk``, nor a property ``.s``."""
    node = _syntax(value)
    if node is None:
        return value
    code = value.encode()
    out: list[str] = []
    at = 0
    stack = [node]
    while stack:
        one = stack.pop()
        said = code[one.start_byte : one.end_byte].decode("utf-8", "replace")
        if one.type != "property_identifier" and said in numbers:
            out.append(code[at : one.start_byte].decode("utf-8", "replace"))
            out.append(numbers[said])
            at = one.end_byte
            continue
        stack.extend(reversed(one.children))
    out.append(code[at:].decode("utf-8", "replace"))
    return "".join(out)
