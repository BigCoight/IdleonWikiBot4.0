"""What each refinery salt costs to unlock, from the refinery screen's own list.

The screen's ``init`` pushes the list, after its two ``"Blank"`` slots::

    this._DummyList=[], this._DummyList.push(0), this._DummyList.push(0),
    this._DummyList.push(40), ..., this._GenINFO.push(this._DummyList)

and unlocks salt ``s`` (from 0) for ``list[s + 1]`` of the salt before it,
taken from storage. The first salt is open from the start.

The list's index is the one the screen reads a cost at, next to the salt's
name (``"Refinery" + Math.round(s + 3 * page)``): ``this._GenINFO[69][1 + ...]``;
the list is the value the screen's ``init`` pushes at that index
(:func:`core.extract.pushed.pushed_at`).
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    enclosing_behaviour,
    literal,
    matches,
    strings_equal_to,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.pushed import pushed_at
from idleonwikibot.facts.shapes.anchors import around
from idleonwikibot.models._core.base import Model

#: ``this._GenINFO[N][1 + ...]``, or ``[1 + ... | 0]``: the screen reading a
#: list one past the salt.
READS = tuple(
    "((subscript_expression object: (subscript_expression object: (member_expression object: (this)"
    f" property: (property_identifier) @list) index: (number) @at) index: {index})"
    ' (#eq? @list "_GenINFO") (#eq? @one "1"))'
    for index in (
        "(binary_expression left: (number) @one)",
        "(binary_expression left: (binary_expression left: (number) @one))",
    )
)


def read_refinery_unlocks(root: Node, source: bytes) -> Record:
    """``{"costs": [salt 0's, salt 1's, ...]}``, each in the salt before it; 0 for the first.

    Raises:
        FactNotFound: If the screen does not read one list one past the salt, or
            the list is not pushed as literals.
    """
    reads: set[tuple[str, int]] = set()
    prototypes = behaviour_prototypes(root, source)
    for name in strings_equal_to(root, "Refinery"):
        joined = name.parent
        if joined is None or joined.type != "binary_expression":
            continue
        statement = around(joined, 4000)
        for one in (found for query in READS for found in matches(statement, query)):
            reads.add((enclosing_behaviour(prototypes, one["at"]), int(literal(one["at"], source))))
    if len(reads) != 1:
        raise FactNotFound(f"the refinery screen reads a salt's cost from {len(reads)} lists, not one")
    behaviour, index = reads.pop()
    listed = pushed_at(prototypes[behaviour], source, index)
    if not isinstance(listed, list):
        raise FactNotFound(f"_GenINFO[{index}] is pushed as one value, not a list")
    return {"costs": [int(float(value)) for value in listed[1:]]}


class RefineryUnlocksRecord(Model):
    """The ``refinery_unlocks`` record."""

    costs: list[int]


REFINERY_UNLOCKS = Fact(
    name="refinery_unlocks",
    at=WHOLE_FILE,
    about="what each refinery salt costs to unlock, in the salt before it",
    read=read_refinery_unlocks,
    gives=RefineryUnlocksRecord,
)
