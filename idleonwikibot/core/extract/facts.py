"""Facts the game keeps inside its logic rather than in a table.

Most of what the game knows is a data section, and the section pass evaluates
those. Some of it is not: a handful of numbers sit as literals inside a
``_customBlock_`` function and appear in no table at all, in any spelling. The
companion pull's odds are the case that forced this -- **checked as fractions
and as the percentages the wiki prints, and absent both ways.**

**Each fact is a named record, not a loose value.** A reader returns a mapping
with field names on it, so a repository reads ``thresholds`` rather than
element two of an unlabelled list, and a build that changes the shape fails
where the name is missing instead of silently shifting an index.

**A fact says what it refuses.** Every reader raises rather than guessing when
the code has moved, and the pass records that against the fact by name, so a
patch that relocates something is a line in the report rather than a repository
that quietly holds nothing.

This is not a way to read the whole of the game's logic. 236 ``_customBlock_``
functions hold two million characters and the largest are procedures --
``initialize3``, ``OnPlayStart4``, ``MonsterKill`` -- which no repository wants.
It is for the narrow case: **a constant the game ships nowhere else.**
"""

from __future__ import annotations

import json
import time
from collections.abc import Callable, Collection, Iterator
from contextlib import AbstractContextManager, contextmanager, nullcontext
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Protocol

from pydantic import BaseModel, ValidationError
from tree_sitter import Node, Tree

from idleonwikibot.core.extract.errors import ExtractionError, FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import Definition, find_definitions
from idleonwikibot.core.extract.watched_source import Span, WatchedSource
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.reads import Reads, recording

#: How a refusal shows what it matched: characters of each match, and how many matches.
SHOWN_CHARS = bot_parameter(60, why="a refusal line stays short")
SHOWN_MATCHES = bot_parameter(6, why="a refusal lists a few matches, not all")

if TYPE_CHECKING:
    from idleonwikibot.repos._core.places import Place

#: The section the records are written to, beside the game's own sections.
FACTS_SECTION = "_customblocks"

#: One fact's record: named fields, or the JSON a shape reads, ready to be written as JSON.
Record = Json

#: Reads one fact out of the code it lives in.
Reader = Callable[[Node, bytes], Record]


@dataclass(frozen=True, slots=True)
class Block:
    """One ``_customBlock_`` function: the reader is handed its body.

    Most facts are a constant inside one dispatch function, and naming it keeps
    the search to that function.
    """

    #: The function, without the ``_customBlock_`` prefix.
    name: str


@dataclass(frozen=True, slots=True)
class Branch:
    """One branch of a ``_customBlock_`` dispatch function: the reader is handed
    the expression it returns for ``key``, as
    :func:`core.extract.code_literals.branch_value` finds it."""

    block: str
    key: str


@dataclass(frozen=True, slots=True)
class WholeFile:
    """The whole bundle: the reader is handed the tree's root.

    For a value the game keeps on an actor or a scene rather than in a dispatch
    function. **Every such reader starts from ten million nodes**, so a query it
    shares with others goes through a :class:`Memo`.
    """


#: Where a fact is read from.
type Where = Block | Branch | WholeFile

#: The whole bundle, for ``at=``.
WHOLE_FILE = WholeFile()


@dataclass(frozen=True, slots=True)
class Fact[M: BaseModel]:
    """One named record read out of the game's code.

    Declared once, in a module of :mod:`facts`, and found there by
    :func:`facts._core.registry.all_facts`: nothing lists it by hand.
    """

    #: What the record is filed under in ``_customblocks.json``.
    name: str
    #: What it is, in one line, for the extraction report.
    about: str
    #: Where the reader is pointed.
    at: Where
    read: Reader
    #: The record's model. The extract stage refuses a record that does not
    #: validate against it, and a repository reads the fact as one. A
    #: ``RootModel`` where the record is a mapping keyed by data rather than
    #: by field names.
    gives: type[M]
    #: The first build whose code no longer holds the rule, where the game
    #: removed it. A refusal there is the removal, recorded as retired, not a
    #: break; the builds before it still read.
    retired_in: str | None = field(default=None)
    #: The system whose code the fact reads (``overrides/layout/places.toml``); a fact
    #: whose code is several systems' own names each, and sits in their shared folder.
    place: Place | tuple[Place, ...] = field(kw_only=True)

    def validate(self, record: Record) -> M:
        """The record as its model.

        Raises:
            FactNotFound: If the record does not fit the model, naming both.
        """
        try:
            return self.gives.model_validate(record)
        except ValidationError as error:
            raise FactNotFound(
                f"the record does not fit {self.gives.__name__}: {error}"
            ) from error


#: What a reader's answer is remembered by: what it asked, then the node's kind and byte span.
type MemoryKey = tuple[str | int, ...]

class _Forgets(Protocol):
    def forget(self) -> None: ...


#: Every memo, emptied when the outermost pass ends.
_MEMOS: list[_Forgets] = []
#: One entry per open :func:`remembering` block: a memo holds answers only inside one.
_open: list[None] = []


class Memo[T]:
    """One kind of answer the readers of a facts pass share (a query's captures, a bundle's strings), by
    what was asked. Its keys are byte spans, which name a node only within one tree."""

    def __init__(self) -> None:
        self._held: dict[MemoryKey, T] = {}
        _MEMOS.append(self)

    def holds(self, key: MemoryKey) -> bool | None:
        """Whether ``key`` is held, or ``None`` outside :func:`remembering`."""
        return key in self._held if _open else None

    def remembered(self, key: MemoryKey, work: Callable[[], T]) -> T:
        """``work()``, once per ``key`` while a pass is :func:`remembering`."""
        if not _open:
            return work()
        if key not in self._held:
            self._held[key] = work()
        return self._held[key]

    def forget(self) -> None:
        self._held.clear()


@contextmanager
def remembering() -> Iterator[None]:
    """Keep what each :class:`Memo` is given until the block ends.

    A pass reads one tree many times, and some readers ask the same question of
    the same node thousands of times over. The memory is dropped at the end of
    the outermost pass, so no answer outlives the tree it was worked out on.
    """
    _open.append(None)
    try:
        yield
    finally:
        _open.pop()
        if not _open:
            for memo in _MEMOS:
                memo.forget()


def exactly_one[T](found: Collection[T], what: str) -> T:
    """The one item of ``found``: the standard refusal where the code holds
    a thing other than once, ``<what> matched N times, wanted 1``, with what
    it matched.

    Raises:
        FactNotFound: If ``found`` holds other than one item.
    """
    if len(found) == 1:
        return next(iter(found))
    plain = all(isinstance(one, (str, int, float, tuple)) for one in found)
    shown = ", ".join(sorted(repr(one)[:SHOWN_CHARS] for one in found)[:SHOWN_MATCHES]) if plain else ""
    raise FactNotFound(f"{what} matched {len(found)} times, wanted 1" + (f": {shown}" if shown else ""))


def block_body(
    tree: Tree, source: bytes, block: str, definitions: list[Definition] | None = None
) -> Node | None:
    """The definition of one ``_customBlock_`` function.

    The name appears at every call site as well, and those are a few dozen
    bytes each; the definition is the large one, so the longest wins.

    Args:
        definitions: The tree's definitions, where the caller already has them.
            Finding them walks the whole bundle, four seconds a time.
    """
    wanted = f"_customBlock_{block}"
    listed = definitions if definitions is not None else find_definitions(tree)
    found = [one for one in listed if one.name.endswith(wanted)]
    if not found:
        return None
    return max(found, key=_body_length).body


def _body_length(definition: Definition) -> int:
    return definition.body.end_byte - definition.body.start_byte


def read_facts[M: BaseModel](
    tree: Tree,
    source: bytes,
    facts: tuple[Fact[M], ...],
    seconds: dict[str, float] | None = None,
    asked: set[str] | None = None,
    spans: dict[str, set[Span]] | None = None,
) -> tuple[dict[str, Record], dict[str, str]]:
    """Read every fact, keeping what failed apart from what did not.

    Args:
        seconds: Filled with the time each fact took to read, by name.
        asked: Filled with the facts that asked more than their own code (a walk of every fact).
        spans: Filled with the bytes each fact took, where ``source`` is a :class:`WatchedSource`.

    Returns:
        The records by name, and the refusals by name. **A fact that could not
        be read is absent from the first rather than present and empty**, so a
        repository reading it finds nothing rather than a convincing nothing.
    """
    records: dict[str, Record] = {}
    refused: dict[str, str] = {}
    definitions: list[Definition] | None = None
    with remembering():
        for fact in facts:
            started = time.monotonic()
            reads = Reads()
            try:
                if not isinstance(fact.at, WholeFile) and definitions is None:
                    definitions = find_definitions(tree)
                with recording(reads), _watching(source, fact.name, spans):
                    record = fact.read(pointed(tree, source, fact.at, definitions), source)
                # Validated as it is written: JSON makes a key a string and a
                # tuple a list, and a repository reads the written form.
                written: Json = json.loads(json.dumps(record, ensure_ascii=False))
                fact.validate(written)
                records[fact.name] = record
            except (FactNotFound, ExtractionError) as error:
                # A fact that cannot read its build (an asset manifest of an older form) is that
                # fact's refusal; the facts beside it still read.
                refused[fact.name] = retired(fact, str(error))
            if asked is not None and reads.inputs:
                asked.add(fact.name)
            if seconds is not None:
                seconds[fact.name] = time.monotonic() - started
    return records, refused


def _watching(source: bytes, name: str, spans: dict[str, set[Span]] | None) -> AbstractContextManager[None]:
    if spans is None or not isinstance(source, WatchedSource):
        return nullcontext()
    return source.watched(spans.setdefault(name, set()))


#: How a retired fact's refusal opens, so a report tells a removal from a break.
RETIRED = "retired in "


def retired[M: BaseModel](fact: Fact[M], why: str) -> str:
    """``why`` as recorded: a retired fact's refusal says so first."""
    return why if fact.retired_in is None else f"{RETIRED}{fact.retired_in}: the game removed this rule ({why})"


def pointed(
    tree: Tree, source: bytes, at: Where, definitions: list[Definition] | None
) -> Node:
    """The node a reader is handed for ``at``.

    Raises:
        FactNotFound: If the block, or the branch, is not in this build.
    """
    if isinstance(at, WholeFile):
        return tree.root_node
    name = at.name if isinstance(at, Block) else at.block
    body = block_body(tree, source, name, definitions)
    if body is None:
        raise FactNotFound(f"_customBlock_{name} is not in this build")
    if isinstance(at, Block):
        return body
    # Imported here: code_literals reads facts through this module's types.
    from idleonwikibot.core.extract.code_literals import branch_value

    return branch_value(body, source, at.key)


def walk(node: Node) -> list[Node]:
    """Every node under this one, the node itself included."""
    found: list[Node] = []
    stack = [node]
    while stack:
        one = stack.pop()
        found.append(one)
        stack.extend(one.children)
    return found

__all__ = ["FactNotFound"]
