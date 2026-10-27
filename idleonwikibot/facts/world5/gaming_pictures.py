"""Which picture the Gaming screen draws for the Elegant Seashell, by its rank.

The import screen draws the seashell as::

    addImgInst("GamingItem3_" + Math.min(15, Math.min(9, rank) + Math.floor(Math.max(0, (rank - 9) / 5))) + ".png")

so each rank below ``singles`` has its own picture, every ``every`` ranks after
share one, and no picture past ``cap`` is drawn.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model

#: The seashell's rank as the screen reads it.
RANK = "GamingSprout[28][2]"


def _record(holes: dict[str, Any]) -> Record:
    """The holes as the record, once the single pictures end where the shared start.

    Raises:
        FactNotFound: If the two thresholds differ.
    """
    if holes["singles"] != holes["past"]:
        raise FactNotFound(
            f"the seashell's single pictures end at {holes['singles']} and the shared ones start past {holes['past']}"
        )
    return {"cap": holes["cap"], "singles": holes["singles"], "every": holes["every"]}


class SeashellPicturesRecord(Model):
    """The ``seashell_pictures`` record."""

    cap: int
    singles: int
    every: int


SEASHELL_PICTURES = Fact(
    name="seashell_pictures",
    at=WHOLE_FILE,
    about="which picture the Elegant Seashell is drawn with at each rank",
    read=Pieces(
        anchor=Literal("GamingItem3_"),
        pieces=(
            f'"GamingItem3_" + min($cap, min($singles, {RANK}) + floor(max(0, ({RANK} - $past) / $every))) + ".png"',
        ),
        holes={"cap": Int(1, 1000), "singles": Int(0, 1000), "past": Int(0, 1000), "every": Int(1, 1000)},
        record=_record,
    ),
    gives=SeashellPicturesRecord,
)
