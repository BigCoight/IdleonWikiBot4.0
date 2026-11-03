"""The talents whose computed value is a list, and how long the code makes it.

The talent pass keeps some talents' values as a list, one entry a skill, filled
with zeros by a loop and then stored under the talent's number::

    for (s = 0; 9 > s; ) { s++, DNSM.h.CalcTalentDLz.push(0), DNSM.h.CalcTalentDL2z.push(0) }
    DNSM.h.CalcTalentMAP.h[42] = DNSM.h.CalcTalentDLz

so a read of ``CalcTalentMAP[42][n]`` at ``n`` past the list's length reads
nothing the code fills.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Code, Int
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import number, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class TalentComputedLists(Model):
    """The ``talent_computed_lists`` record: a talent's number to its computed list's length."""

    lengths: dict[str, int]


def _lengths(found: Json) -> Record:
    """Each talent stored as a list some loop fills, with the loop's length; a talent stored as
    two lists, or a list two loops fill to different lengths, refuses."""
    filled = table(table(found)["filled"])
    lengths: dict[str, int] = {}
    for one in rows(table(found)["stored"]):
        listed, talent = str(one["list"]), str(one["talent"])
        if listed not in filled:
            continue
        length = int(number(filled, listed))
        if lengths.setdefault(talent, length) != length:
            raise FactNotFound(f"talent {talent} is stored as lists of {lengths[talent]} and {length}")
    return {"lengths": {talent: lengths[talent] for talent in sorted(lengths, key=int)}}


TALENT_COMPUTED_LISTS = Fact(
    name="talent_computed_lists",
    at=WHOLE_FILE,
    about="the talents whose computed value is a list, and the list's length",
    read=Pieces(
        anchor=Name("CalcTalentMAP"),
        pieces=(
            Each("DNSM.h.CalcTalentMAP.h[$talent] = $list", into="stored"),
            Each("for ($$$; $length > s; ) { s++, $$$, $filled.push(0), $$$ }", into="filled", keyed="filled"),
        ),
        holes={"talent": Int(), "list": Code(), "length": Int(), "filled": Code()},
        record=_lengths,
    ),
    gives=TalentComputedLists,
    place=Place("Talents"),
)
