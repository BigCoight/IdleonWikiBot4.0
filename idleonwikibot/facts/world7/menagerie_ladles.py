"""What the Blue Jellyfish does with the Cooking Ladles given to it, each new day.

In the daily reset (the code that also restocks the Emperor's tries)::

    0 < Menagerie[0][5] && (
        CookMaster[1][3] = CookMaster[1][3] + Menagerie[0][5],
        <the cooking timer> = <the cooking timer> + 3600 * Menagerie[0][5])

so every Ladle the jelly holds (``Menagerie[0][5]``) counts as one more Ladle
used and adds ``seconds`` of Cooking, every day. The Ladles are never taken out.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world_7.luminous_menagerie.menagerie_ladles import (
    MenagerieLadles,
)
from idleonwikibot.repos._core.places import Place


def _record(holes: dict[str, Any]) -> Record:
    return {"seconds": holes["seconds"]}


MENAGERIE_LADLES = Fact(
    name="menagerie_ladles",
    at=WHOLE_FILE,
    about="the Cooking time each Ladle the Blue Jellyfish holds gives every day",
    read=Pieces(
        anchor=Literal("MaxEmperorAttemptStack"),
        pieces=(
            "CookMaster[1][3] = CookMaster[1][3] + Menagerie[0][5]",
            "$_ + $seconds * Menagerie[0][5]",
        ),
        holes={"seconds": Number(1, 1e6)},
        record=_record,
    ),
    gives=MenagerieLadles,
    publish=OneRow("menagerie", place=Place("Luminous Menagerie")),
)
