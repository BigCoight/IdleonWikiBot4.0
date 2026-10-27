"""Which of `CogMatrices`' entries each boost area of a cog draws.

The construction board draws a boost cog's area from ``CogMatrices``, and picks
the entry by the cog's area word, in the Rift's behaviour
(``scripts.ActorEvents_481``, the board's drawing)::

    if ("adjacent" == this._GenINFO[15]) this._dummynumber3 = 0, ...
    else if ("diagonal" == this._GenINFO[15]) this._dummynumber3 = 1, ...

and then reads ``CogMatrices[this._dummynumber3]``. So the word names the entry.
A word whose branch sets no entry (``row``, ``column``) is drawn in code and is
recorded with none; an entry no word picks is picked by nothing.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    literal,
    matches,
    text_of,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: The behaviour that draws the board.
BOARD = "scripts.ActorEvents_481"

#: The scratch slot holding the selected cog's area word, and the field the
#: drawing sets to the entry it reads.
AREA_WORD, ENTRY = "15", "_dummynumber3"


def read_cog_areas(root: Node, source: bytes) -> Record:
    """Each area word and the `CogMatrices` entry its branch sets, or none.

    Every drawing of the board that picks an entry must pick the same one for a
    word; two that disagree are refused, since either could be the game's.

    Raises:
        FactNotFound: If no branch tests the area word, or two disagree.
    """
    prototype = behaviour_prototype(root, source, BOARD)
    tests = matches(
        prototype,
        "((binary_expression left: (string (string_fragment) @word) right:"
        " (subscript_expression object: (member_expression object: (this)"
        " property: (property_identifier) @list) index: (number) @at)) @test"
        ' (#eq? @list "_GenINFO") (#eq? @at "' + AREA_WORD + '"))',
    )
    areas: dict[str, int | None] = {}
    for test in tests:
        branch = _branch_tested_by(test["test"])
        if branch is None:
            continue
        word = text_of(test["word"], source)
        entry = _entry_set(branch, source)
        if word in areas and areas[word] != entry:
            raise FactNotFound(f"{word!r} picks entry {areas[word]} and {entry}")
        areas[word] = entry
    if not areas:
        raise FactNotFound(f"no branch in {BOARD} tests _GenINFO[{AREA_WORD}]")
    return {"areas": [{"word": word, "entry": entry} for word, entry in areas.items()]}


def _branch_tested_by(test: Node) -> Node | None:
    """The consequence of the ``if`` whose condition ends in ``test``.

    The minifier folds the statements before an ``if`` into its condition with
    the comma operator, so the test is the last element of a sequence as often
    as it is the whole condition.
    """
    node = test
    while node.parent is not None and node.parent.type in (
        "sequence_expression",
        "parenthesized_expression",
    ):
        if node.next_named_sibling is not None:
            return None
        node = node.parent
    statement = node.parent
    if statement is None or statement.type != "if_statement":
        return None
    if statement.child_by_field_name("condition") != node:
        return None
    return statement.child_by_field_name("consequence")


def _entry_set(consequence: Node, source: bytes) -> int | None:
    """The number a branch assigns to ``this._dummynumber3``, if it assigns one.

    The ``else`` of the ``if`` is its alternative, not part of this
    consequence, so the next word's branch is not looked at.
    """
    found = matches(
        consequence,
        "((assignment_expression left: (member_expression object: (this)"
        " property: (property_identifier) @field) right: (number) @entry)"
        ' (#eq? @field "' + ENTRY + '"))',
    )
    values = {int(literal(one["entry"], source)) for one in found}
    if len(values) > 1:
        raise FactNotFound(f"one branch sets {ENTRY} to {sorted(values)}")
    return values.pop() if values else None


class Area(Model):
    """One of ``CogBoostAreasRecord.areas``."""

    word: str
    entry: int | None


class CogBoostAreasRecord(Model):
    """The ``cog_boost_areas`` record."""

    areas: list[Area]


COG_BOOST_AREAS = Fact(
    name="cog_boost_areas",
    at=WHOLE_FILE,
    about="the CogMatrices entry the board draws for each cog area word",
    read=read_cog_areas,
    gives=CogBoostAreasRecord,
)
