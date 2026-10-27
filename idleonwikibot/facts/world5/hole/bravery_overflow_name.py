"""What the Bravery monument names a foe past its list, from ``Bravery_EnemyName``.

The foes are named from ``HolesInfo[33]``; a fight past the end of that list
is named by a fixed text and a number counting from 1::

    n < HolesInfo[33].length ? HolesInfo[33][n] : ";]_BORED_GAMER_" + (n + 1 - length)

The record: ``{"prefix": ";]_BORED_GAMER_", "list": 33}``.
"""

from __future__ import annotations

from typing import Any

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model

#: The foes' list, and the foe's place in it.
LIST, FOE = "CustomLists.h.HolesInfo[$list]", "$foe"


def _record(holes: dict[str, Any]) -> Record:
    return {"prefix": holes["prefix"], "list": holes["list"]}


class BraveryOverflowNameRecord(Model):
    """The ``bravery_overflow_name`` record."""

    prefix: str
    list_: int = Field(alias='list')


BRAVERY_OVERFLOW_NAME = Fact(
    name="bravery_overflow_name",
    at=WHOLE_FILE,
    about="what the Bravery monument names a foe past the end of its list",
    read=Pieces(
        anchor=Literal("Bravery_EnemyName"),
        pieces=(f"{LIST}.length > {FOE} ? {LIST}[{FOE}] : $prefix + round({FOE} + 1 - {LIST}.length)",),
        holes={"list": Int(0, 1000), "foe": Code(), "prefix": Text()},
        record=_record,
    ),
    gives=BraveryOverflowNameRecord,
)
