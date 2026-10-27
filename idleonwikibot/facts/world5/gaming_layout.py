"""Where Gaming's Palette colours and Superbits sit on their screens, as the code draws them.

The Palette draws colour ``s`` at::

    x = x0 + floor((s + .5) / per_row) % 2 * shift + step * ceil(s - floor(per_row * floor((s + .5) / per_row)))
    y = y0 + row_step * floor((s + .5) / per_row)

so rows alternate between ``floor(per_row)`` and ``ceil(per_row)`` colours,
every other row shifted by ``shift`` (half a ``step``).

The Superbits screen draws a page of ``page`` upgrades, ``page * p + r`` on
page ``p``, in rows of ``columns`` (an upgrade opens once the one ``columns``
before it, above it, is bought).
"""

from __future__ import annotations

from typing import Any

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model

#: The Palette colour's place, and the Superbits page's row of ``GamingUpg``.
PLACE = "$place"
ROW = "$row"


def _record(holes: dict[str, Any]) -> Record:
    return {
        "palette": {"per_row": holes["per_row"], "shift": holes["shift"], "step": holes["step"]},
        "superbits": {"page": holes["page"], "columns": holes["columns"]},
    }


class GamingLayoutPalette(Model):
    """``GamingLayoutRecord.palette``."""

    per_row: float
    shift: float
    step: float


class GamingLayoutSuperbits(Model):
    """``GamingLayoutRecord.superbits``."""

    page: int
    columns_: int = Field(alias="columns")


class GamingLayoutRecord(Model):
    """The ``gaming_layout`` record."""

    palette: GamingLayoutPalette
    superbits: GamingLayoutSuperbits


#: The Palette's colours sit in staggered rows of ``per_row``; the Superbits
#: page draws ``page`` upgrades, ``columns`` to a row, a neighbour one row up
#: being ``columns`` places back.
GAMING_LAYOUT = Fact(
    name="gaming_layout",
    at=WHOLE_FILE,
    about="where Gaming's Palette colours and Superbits sit on their screens",
    read=Pieces(
        anchor=Name("_UIinventory13"),
        pieces=(
            f"$_.attachImageToActor(this._UIinventory13[40][{PLACE}], this.actor, round($_"
            f" + floor(({PLACE} + 0.5) / $per_row) % 2 * $shift"
            f" + $step * ceil({PLACE} - floor($per_row * floor(({PLACE} + 0.5) / $per_row)))), $$$)",
            Same(f"CustomLists.h.GamingUpg[this._GenINFO[203] * $page + {ROW}][3]"),
            Same(
                f'{ROW} - $columns >= 0 && ("" + Gaming[12]).indexOf("" + Number2Letter[this._GenINFO[203]'
                f" * $page + ({ROW} - $columns)]) != -1 && (this._DN1 = 1)"
            ),
        ),
        holes={
            "per_row": Number(0, 100), "shift": Number(-1000, 1000), "step": Number(-1000, 1000),
            "page": Int(1, 1000), "columns": Int(1, 100), "place": Code(), "row": Code(),
        },
        record=_record,
    ),
    gives=GamingLayoutRecord,
)
