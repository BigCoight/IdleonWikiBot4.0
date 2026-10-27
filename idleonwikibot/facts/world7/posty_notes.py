"""How many Posty Notes a Research level gives, as the game's code counts them.

    "PostyNotesOwned"==e) return Math.min(14, Math.floor(c.asNumber(Lv0[20]) / 10))

so note ``n`` (from 1) arrives at Research level ``levels_per_note * n``, and
there are at most ``most`` notes.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model


def _record(holes: dict[str, Any]) -> Record:
    return {"levels_per_note": holes["per"], "most": holes["most"]}


class PostyNotesRecord(Model):
    """The ``posty_notes`` record."""

    levels_per_note: float
    most: float


POSTY_NOTES = Fact(
    name="posty_notes",
    at=WHOLE_FILE,
    about="the Research levels the Posty Notes arrive at",
    read=Pieces(
        anchor=Literal("PostyNotesOwned"),
        pieces=('if ($_ == "PostyNotesOwned") { return min($most, floor(Lv0[20] / $per)) }',),
        holes={"most": Number(0, 1e6), "per": Number(0, 1e6)},
        record=_record,
    ),
    gives=PostyNotesRecord,
)
