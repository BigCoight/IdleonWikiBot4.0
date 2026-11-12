"""The palette colours whose bonus the game's code reads, by the colour's number.

A colour's bonus is read as ``GamingStatType("PaletteBonus", n, 0)``; the screen's own reads (the colour
under the cursor, ``-1`` to work every bonus out again) name no colour and are left out. A colour no
read names gives nothing, whatever its text says.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class PaletteReadsRecord(Model):
    """The ``palette_reads`` record: each colour number a read names, once, in order."""

    read: list[int]


def _record(holes: dict[str, Json]) -> Record:
    """The whole-number colours the reads name."""
    named = {str(one) for one in entries(holes, "colour")}
    read: list[Json] = [int(one) for one in sorted((one for one in named if one.isdigit()), key=int)]
    return {"read": read}


PALETTE_READS = Fact(
    name="palette_reads",
    at=WHOLE_FILE,
    about="the palette colours whose bonus the game's code reads",
    read=Pieces(
        anchor=Literal("PaletteBonus"),
        pieces=(Each('GamingStatType("PaletteBonus", $colour, $_)'),),
        holes={"colour": Code()},
        record=_record,
    ),
    gives=PaletteReadsRecord,
    place=Place("Gaming"),
)
