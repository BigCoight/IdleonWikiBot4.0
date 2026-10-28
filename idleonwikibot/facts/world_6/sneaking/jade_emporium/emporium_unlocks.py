"""What a Jade Emporium upgrade unlocks elsewhere: a lab bonus, a raised count, a range of jewels.

Each reads ``Ninja("EmporiumBonus", n, 0)``, upgrade ``n`` owned when it is 1:

- **Lab bonuses**: ``for (i < N) LabMainBonus.length < K + i && 1 == EmporiumBonus(B + i)
  && LabMainBonus.push(NinjaInfo[R + i])``: upgrade ``B + i`` adds row ``R + i`` of
  ``NinjaInfo`` to the lab's bonuses.
- **Set values**: ``1 == EmporiumBonus(n) && (List[a][b] = v)``: owning the
  upgrade sets a list's cell (The Edge's artifact count, ``IslandInfobox[14][2] = 4``).
- **Ranges**: ``lo <= x && hi >= x && 1 != EmporiumBonus(n)``: without the
  upgrade, the options ``lo`` to ``hi`` are passed over (the Jewel Spinner's
  jewels 18 to 20).

Each test is read by a pattern on its canonical tree; the code is found from
the pushes onto the lab's bonuses and the reads of ``EmporiumBonus``.
"""

from __future__ import annotations

from typing import TypedDict

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.composite import MemberOf
from idleonwikibot.facts.shapes.holes import Code, Int
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import dug, rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

COUNT = Int()


def _record(values: dict[str, Json]) -> Record:
    """Each upgrade's lab bonuses, the cells it sets and the ranges it keeps shut.

    Raises:
        FactNotFound: If none is found.
    """
    lab: list[Json] = [
        {"upgrade": dug(loop, int, "first_upgrade") + at, "row": dug(loop, int, "first_row") + at}
        for loop in rows(values, "lab") for at in range(dug(loop, int, "bound"))
    ]
    sets: list[Json] = [{"upgrade": one["upgrade"], "list": one["list"], "at": [one["a"], one["b"]], "value": one["value"]}
            for one in rows(values, "sets")]
    ranges: list[Json] = []
    for one in rows(values, "ranges"):
        ranged = {"upgrade": one["shut_by"], "from": one["from"], "to": one["to"]}
        if ranged not in ranges:
            ranges.append(ranged)
    if not lab and not sets and not ranges:
        raise FactNotFound("no Jade Emporium upgrade unlocks a lab bonus, a value or a range")
    return {"lab": lab, "sets": sets, "ranges": ranges}


class SetRow(TypedDict):
    """One of ``EmporiumUnlocksRecord.sets``."""

    upgrade: int
    list: str
    at: list[int]
    value: int

class EmporiumUnlocksRecord(Model):
    """The ``emporium_unlocks`` record."""

    #: Each upgrade and the ``NinjaInfo`` row it adds to the lab's bonuses.
    lab: list[dict[str, int]]
    #: Each upgrade, the list and cell it sets, and the value.
    sets: list[SetRow]
    #: Each upgrade and the options passed over without it.
    ranges: list[dict[str, int]]


#: What a Jade Emporium upgrade unlocks elsewhere.
EMPORIUM_UNLOCKS = Fact(
    name="emporium_unlocks",
    at=WHOLE_FILE,
    about="what a Jade Emporium upgrade unlocks elsewhere: a lab bonus, a raised count, a range of jewels",
    read=Pieces(
        anchor=(Literal("EmporiumBonus"), Name("NinjaInfo")),
        pieces=(
            # A loop adding a lab bonus per upgrade owned: upgrade n + i adds row r + i.
            Each(
                "for ($_ = 0; $bound > t; ) { i = t++, $_ && Ninja(\"EmporiumBonus\", round(i + $first_upgrade), 0) == 1"
                " && CustomLists.h.LabMainBonus.push(CustomLists.h.NinjaInfo[i + $first_row]) }",
                least=0, into="lab",
            ),
            # An upgrade owned sets one cell of a list.
            Each('Ninja("EmporiumBonus", $upgrade, 0) == 1 && ($list[$a][$b] = $value)', least=0, into="sets"),
            # An upgrade not owned keeps a range shut.
            Each('$from <= $x && $to >= $x && Ninja("EmporiumBonus", $shut_by, 0) != 1 && $$$', least=0, into="ranges"),
        ),
        holes={
            "bound": COUNT, "first_upgrade": COUNT, "first_row": COUNT,
            "upgrade": COUNT, "list": MemberOf("CustomLists.h"), "a": COUNT, "b": COUNT, "value": COUNT,
            "shut_by": COUNT, "from": COUNT, "to": COUNT, "x": Code(),
        },
        record=_record,
    ),
    gives=EmporiumUnlocksRecord,
    place=Place("Sneaking", "Jade Emporium"),
)
