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

import time
from collections.abc import Callable, Iterator, Mapping
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Any

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.locate import Definition, find_definitions

#: One fact's record: named fields, ready to be written as JSON.
Record = Mapping[str, Any]

#: Reads one fact out of the block it lives in.
Reader = Callable[[Node, bytes], Record]


class FactNotFound(ValueError):
    """A fact is not where it has always been."""


@dataclass(frozen=True, slots=True)
class Fact:
    """One named record read out of one ``_customBlock_`` function."""

    #: What the record is filed under, and what a repository asks for.
    name: str
    #: The function it lives in, without the ``_customBlock_`` prefix.
    #: **None reads the whole file.** Most facts are a constant inside one
    #: dispatch function and naming it keeps the search small, but a value the
    #: game keeps on an actor rather than in its logic is in no such function,
    #: and refusing to look outside them would make it unreadable.
    block: str | None
    #: What it is, in one line, for the extraction report.
    about: str
    read: Reader


#: What readers have worked out so far in the facts pass running, or ``None``
#: outside one. Its keys are byte spans, which name a node only within one tree.
_memory: dict[tuple[Any, ...], Any] | None = None


@contextmanager
def remembering() -> Iterator[None]:
    """Keep what :func:`remembered` is given until the block ends.

    A pass reads one tree many times, and some readers ask the same question of
    the same node thousands of times over. The memory is dropped at the end of
    the pass, so no answer outlives the tree it was worked out on.
    """
    global _memory
    outer = _memory
    _memory = {} if outer is None else outer
    try:
        yield
    finally:
        _memory = outer


def remembered[T](key: tuple[Any, ...], work: Callable[[], T]) -> T:
    """``work()``, once per ``key`` while a pass is :func:`remembering`."""
    if _memory is None:
        return work()
    if key not in _memory:
        _memory[key] = work()
    found: T = _memory[key]
    return found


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
    return max(found, key=lambda one: one.body.end_byte - one.body.start_byte).body


def read_facts(
    tree: Tree,
    source: bytes,
    facts: tuple[Fact, ...],
    seconds: dict[str, float] | None = None,
) -> tuple[dict[str, Record], dict[str, str]]:
    """Read every fact, keeping what failed apart from what did not.

    Args:
        seconds: Filled with the time each fact took to read, by name.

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
            if fact.block is None:
                body = tree.root_node
            else:
                if definitions is None:
                    definitions = find_definitions(tree)
                found = block_body(tree, source, fact.block, definitions)
                if found is None:
                    refused[fact.name] = f"_customBlock_{fact.block} is not in this build"
                    continue
                body = found
            started = time.monotonic()
            try:
                records[fact.name] = fact.read(body, source)
            except FactNotFound as error:
                refused[fact.name] = str(error)
            if seconds is not None:
                seconds[fact.name] = time.monotonic() - started
    return records, refused


def walk(node: Node) -> list[Node]:
    """Every node under this one, the node itself included."""
    found: list[Node] = []
    stack = [node]
    while stack:
        one = stack.pop()
        found.append(one)
        stack.extend(one.children)
    return found
