"""The words the Research screen writes under the shape picked.

    this._DT1="Multiplies_Grid_Bonuses_by_"+y.replace(""+k._customBlock_NotateNumber(
        1+c.asNumber(CustomLists.h.Research[5][0|this._GenINFO[6]])/100,"MultiplierInfo"),"#","")+"x"

so a shape's line is ``head``, then one plus its bonus in hundredths written as
``MultiplierInfo`` writes it (two decimals below a million), then ``tail``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Number, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class ResearchShapeTextRecord(Model):
    """The ``research_shape_text`` record: the words before and after a shape's
    multiplier, and what its bonus is divided by."""

    head: str
    tail: str
    per: float


RESEARCH_SHAPE_TEXT = Fact(
    name="research_shape_text",
    at=WHOLE_FILE,
    about="the Research screen's line under the shape picked",
    read=Pieces(
        anchor=Literal("Multiplies_Grid_Bonuses_by_"),
        pieces=(
            'this._DT1 = $head + $_.replace("" + NotateNumber(1 + CustomLists.h.Research[5][$_] / $per, "MultiplierInfo"),'
            ' "#", "") + $tail',
        ),
        holes={
            "head": Text(spaced=True),
            "tail": Text(spaced=True),
            "per": Number(),
        },
    ),
    gives=ResearchShapeTextRecord,
    place=Place("Research"),
)
