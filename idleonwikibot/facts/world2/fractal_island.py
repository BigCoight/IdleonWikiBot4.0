"""Fractal Island's bonuses and the hours each one needs, from the island's screen.

The island's screen pushes its eight bonuses' texts, then the hours on the
island each opens at, then fills ``DNSM.FracIsBn``::

    this._DL1=[],this._DL1.push("1_in_100000_chance_for_Trophy..."),...,this._GenINFO.push(this._DL1),
    this._DL1=[],this._DL1.push(24),this._DL1.push(200),...,this._GenINFO.push(this._DL1),
    ... OptionsListAccount[184] >= GenINFO[25][r] ... DNSM.FracIsBn = this._DL1

``RandomEvent("FractalIslandBonus", t)`` is ``FracIsBn[t]``: 1 once the
island's hours reach bonus ``t``'s.

The hours list is the one the filling loop compares the island's hours with
(``GenINFO[25]``), and the texts the list pushed just before it, each found by
counting the screen's pushes (:func:`core.extract.pushed.pushed_at`).
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    enclosing_behaviour,
    literal,
    matches,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.pushed import pushed_at
from idleonwikibot.models._core.base import Model

#: ``DNSM.h.FracIsBn = this._DL1``: the screen filling the bonuses' states.
FILLED = (
    "((assignment_expression left: (member_expression property: (property_identifier) @p)"
    ' right: (member_expression object: (this))) @fill (#eq? @p "FracIsBn"))'
)
#: ``this._GenINFO[N][...]``: a list the screen reads by index.
LIST = (
    "((subscript_expression object: (subscript_expression object: (member_expression object: (this)"
    ' property: (property_identifier) @g) index: (number) @at)) (#eq? @g "_GenINFO"))'
)


def read_fractal_island(root: Node, source: bytes) -> Record:
    """The island's bonuses in order, each with its text and the hours it needs.

    Raises:
        FactNotFound: If ``FracIsBn`` is not filled once from a loop over one
            list, or the two lists differ in length.
    """
    fills = [one["fill"] for one in matches(root, FILLED)]
    if len(fills) != 1:
        raise FactNotFound(f"fractal island: DNSM.FracIsBn is filled {len(fills)} times, not once")
    statement = fills[0]
    while statement.parent is not None and not statement.type.endswith("statement"):
        statement = statement.parent
    loop = statement.prev_named_sibling
    if loop is None or loop.type != "for_statement":
        raise FactNotFound("fractal island: FracIsBn is not filled after a loop")
    read = {int(literal(one["at"], source)) for one in matches(loop, LIST)}
    if len(read) != 1:
        raise FactNotFound(f"fractal island: the filling loop reads {len(read)} lists, not one")
    hours_at = read.pop()
    prototype = behaviour_prototypes(root, source)[enclosing_behaviour(behaviour_prototypes(root, source), statement)]
    texts, hours = pushed_at(prototype, source, hours_at - 1), pushed_at(prototype, source, hours_at)
    if not isinstance(texts, list) or not isinstance(hours, list) or not texts or len(texts) != len(hours):
        raise FactNotFound("fractal island: the texts and hours are not two lists of one length")
    return {"bonuses": [{"text": str(said), "hours": float(need)} for said, need in zip(texts, hours, strict=True)]}


class FractalIslandBonusRecord(Model):
    """One bonus of the island: the game's text and the hours on the island it opens at."""

    text: str
    hours: float


class FractalIslandRecord(Model):
    """The ``fractal_island`` record."""

    bonuses: list[FractalIslandBonusRecord]


FRACTAL_ISLAND = Fact(
    name="fractal_island",
    at=WHOLE_FILE,
    about="Fractal Island's bonuses and the hours on the island each opens at",
    read=read_fractal_island,
    gives=FractalIslandRecord,
)
