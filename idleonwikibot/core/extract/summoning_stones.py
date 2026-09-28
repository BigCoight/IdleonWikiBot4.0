"""Which opponents each Summoning stone fields.

The summoning screen picks the current opponent by the stone being played
(``this._GenINFO[146]``), as a position in ``SummonEnemies[0]``::

    this._GenINFO[132] = 0==this._GenINFO[146] ? CL.SummonEnemies[0].indexOf("Pet1")+progress
        : 9==this._GenINFO[146] ? Math.round(CL.SummonEnemies[0].indexOf("rift1")+...)
        : ...
        : CL.SummonEnemies[0].indexOf(CL.DeathNoteMobs[c.asNumber(this._GenINFO[146])-1|0][progress])

so stone 0 starts at one opponent and walks on from it, a few other stones do the
same from their own first opponent, and every other stone ``k`` fields the
monsters of ``DeathNoteMobs[k - offset]``, in that list's order.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of, unwrapped
from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record

#: The screen's current opponent and current stone, as `_GenINFO` entries.
OPPONENT, STONE = 132, 146

#: The lists the choice reads.
ENEMIES, DEATHNOTE = "SummonEnemies", "DeathNoteMobs"


def read_summoning_stones(root: Node, source: bytes) -> Record:
    """Each stone's first opponent, and the Deathnote offset of the others.

    Raises:
        FactNotFound: If no single assignment chooses the opponent, a branch is
            not a stone test, or the last branch does not read ``DeathNoteMobs``.
    """
    found = [
        one["value"]
        for one in matches(
            root,
            "((assignment_expression left: (subscript_expression object: (member_expression"
            " object: (this) property: (property_identifier) @list) index: (number) @at)"
            " right: (ternary_expression) @value)"
            f' (#eq? @list "_GenINFO") (#eq? @at "{OPPONENT}"))',
        )
        if ENEMIES in text_of(one["value"], source)
    ]
    if len(found) != 1:
        raise FactNotFound(f"{len(found)} assignments choose the summoning opponent")
    first: dict[str, str] = {}
    node = found[0]
    while node.type == "ternary_expression":
        stone = _stone(node.child_by_field_name("condition"), source)
        opponent = _first_opponent(node.child_by_field_name("consequence"), source)
        if stone is None or opponent is None:
            raise FactNotFound(
                f"a branch is not a stone test: {text_of(node, source)[:120]}"
            )
        first[str(stone)] = opponent
        alternative = node.child_by_field_name("alternative")
        if alternative is None:
            raise FactNotFound("the choice has no last branch")
        node = unwrapped(alternative)
    offsets = matches(
        node,
        "((subscript_expression object: (member_expression property: (property_identifier) @list)"
        " index: (_) @index)"
        f' (#eq? @list "{DEATHNOTE}"))',
    )
    offset = _offset(offsets[0]["index"], source) if len(offsets) == 1 else None
    if offset is None:
        raise FactNotFound(f"the last branch does not read {DEATHNOTE}[stone - k]")
    return {"first_opponent": first, "deathnote_offset": offset}


def _stone(condition: Node | None, source: bytes) -> int | None:
    """``n`` of ``n == this._GenINFO[146]``."""
    if condition is None:
        return None
    condition = unwrapped(condition)
    if condition.type != "binary_expression" or STONE_TEST not in text_of(
        condition, source
    ):
        return None
    left = condition.child_by_field_name("left")
    value = (
        literal(left, source)
        if left is not None and unwrapped(left).type == "number"
        else None
    )
    return value if isinstance(value, int) else None


#: The stone test's right side, as the bundle writes it.
STONE_TEST = f"this._GenINFO[{STONE}]"


def _first_opponent(branch: Node | None, source: bytes) -> str | None:
    """The one ``SummonEnemies[0].indexOf("id")`` a branch starts from."""
    if branch is None:
        return None
    calls = matches(
        branch,
        "((call_expression function: (member_expression property: (property_identifier) @f)"
        " arguments: (arguments (string (string_fragment) @id)))"
        ' (#eq? @f "indexOf"))',
    )
    return text_of(calls[0]["id"], source) if len(calls) == 1 else None


def _offset(index: Node, source: bytes) -> int | None:
    """``k`` of ``c.asNumber(this._GenINFO[146]) - k`` (with any ``|0``)."""
    node = unwrapped(index)
    if _operator(node, source) == "|":
        left = node.child_by_field_name("left")
        if left is None:
            return None
        node = unwrapped(left)
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if _operator(node, source) != "-" or left is None or right is None:
        return None
    if STONE_TEST not in text_of(left, source):
        return None
    value = literal(right, source)
    return value if isinstance(value, int) else None


def _operator(node: Node, source: bytes) -> str | None:
    """A binary expression's operator, or ``None`` for any other node."""
    operator = (
        node.child_by_field_name("operator") if node.type == "binary_expression" else None
    )
    return text_of(operator, source) if operator is not None else None


SUMMONING_STONES = Fact(
    name="summoning_stones",
    block=None,
    about="the first opponent of each Summoning stone that walks on from one, and the Deathnote offset of the rest",
    read=read_summoning_stones,
)
