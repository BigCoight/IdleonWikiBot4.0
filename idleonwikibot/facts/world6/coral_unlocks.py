"""The Ninja Knowledge rows a Coral Reef coral's level opens.

The Ninja Knowledge screen (``scripts.ActorEvents_623``) shows, and lets a
player buy, row ``r`` of ``NinjaUpg`` past the sixteenth only while one coral's
level is above ``r`` minus a fixed row::

    16 < r ? c.asNumber(Spelunk[13][3]) > Math.round(r - 17) && ... : ...

so row 17 opens at that coral's level 1, row 18 at level 2, and so on. The coral
(``Spelunk[13][k]``) and the first row are literals in each of the screen's
tests, and are read from all of them: tests that disagree are refused.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    literal,
    matches,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: The Ninja Knowledge screen's behaviour.
SCREEN = "scripts.ActorEvents_623"

#: The save list and entry holding the Coral Reef's coral levels.
SAVE, LEVELS = "Spelunk", "13"


def read_coral_unlocks(root: Node, source: bytes) -> Record:
    """The coral whose level opens the rows, and the row it opens at level 1.

    Raises:
        FactNotFound: If no test compares a coral's level with a row, or the
            tests disagree on either number.
    """
    prototype = behaviour_prototype(root, source, SCREEN)
    reads = matches(
        prototype,
        "((subscript_expression object: (subscript_expression object: (call_expression"
        " function: (member_expression property: (property_identifier) @get)"
        " arguments: (arguments (string (string_fragment) @save))) index: (number) @list)"
        " index: (number) @coral) @read"
        ' (#eq? @get "getGameAttribute") (#eq? @save "' + SAVE + '")'
        ' (#eq? @list "' + LEVELS + '"))',
    )
    found: set[tuple[int, int]] = set()
    for read in reads:
        first_row = _row_compared(read["read"], source)
        if first_row is not None:
            found.add((int(literal(read["coral"], source)), first_row))
    if len(found) != 1:
        raise FactNotFound(f"the screen's coral tests read {sorted(found)}")
    coral, first_row = found.pop()
    return {"coral": coral, "first_row": first_row}


def _row_compared(read: Node, source: bytes) -> int | None:
    """``n`` where ``read`` sits in ``c.asNumber(read) > Math.round(r - n)``."""
    call = read.parent.parent if read.parent is not None else None
    comparison = call.parent if call is not None else None
    if comparison is None or comparison.type != "binary_expression":
        return None
    operator = comparison.child_by_field_name("operator")
    right = comparison.child_by_field_name("right")
    if operator is None or text_of(operator, source) != ">" or right is None:
        return None
    arguments = right.child_by_field_name("arguments")
    inner = arguments.named_children if arguments is not None else []
    if len(inner) != 1 or unwrapped(inner[0]).type != "binary_expression":
        return None
    subtraction = unwrapped(inner[0])
    subtracted = subtraction.child_by_field_name("right")
    sign = subtraction.child_by_field_name("operator")
    if subtracted is None or sign is None or text_of(sign, source) != "-":
        return None
    value = literal(subtracted, source)
    if not isinstance(value, int):
        return None
    return value


class CoralNinjaUnlocksRecord(Model):
    """The ``coral_ninja_unlocks`` record."""

    coral: int
    first_row: int


CORAL_UNLOCKS = Fact(
    name="coral_ninja_unlocks",
    at=WHOLE_FILE,
    about="the Coral Reef coral whose level opens Ninja Knowledge rows, and the first row",
    read=read_coral_unlocks,
    gives=CoralNinjaUnlocksRecord,
)
