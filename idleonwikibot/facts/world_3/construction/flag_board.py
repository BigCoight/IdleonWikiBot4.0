"""The Construction board's shape, from the screen that draws it.

The cog board draws its main slots ``96 > e`` at ``x = 188 + 47 * (t - 12 *
Math.floor(t / 12))``, twelve to a row, and, once Research opens them, its tiny
slots ``24 > e`` from slot ``96 + t``, at ``x = 157 + 592 * Math.floor(t / 12)``:
two columns of twelve, one either side. A new account's ``FlagUnlock`` starts
the board's centre open (``-11``)::

    28 <= (i = e++) && 31 >= i || 40 <= i && 43 >= i || ... ? FlagUnlock.push(-11)

so those slots need no flag.

Each value is read from the syntax tree of the loop that draws or opens the
slots: a loop's bound, the number its slot is offset by, and the divisor of
its row or column.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.gathered import Ranges
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class FlagBoardRecord(Model):
    """The ``flag_board`` record."""

    main: int
    per_row: int
    tiny: int
    tiny_from: int
    per_column: int
    open_: list[int] = Field(alias='open')


FLAG_BOARD = Fact(
    name="flag_board",
    at=WHOLE_FILE,
    about="the Construction board's slots, its tiny columns and the centre a new account starts with open",
    read=Join(
        {
            "main": Pieces(
                anchor=Literal("CogSq1.png"),
                # The main board's slots, drawn row by row: unlocked ones as CogSq1.
                pieces=(
                    "for ($_ = 0; $main > e; ) { t = e++, FlagUnlock[t] == -11 && $_,"
                    " engine.attachImageToActor(this._UIinventory9[12][t], this.actor,"
                    " round((t - floor(t / $perRow) * $perRow) * $_ + $_), $$$), $$$ }",
                ),
                holes={"main": Int(), "perRow": Int()},
            ),
            "tiny": Pieces(
                anchor=Literal("CogSq_S0.png"),
                # The tiny slots after the main ones, drawn column by column.
                pieces=(
                    "for ($_ = 0; $tiny > e; ) { t = e++, this._DRI2 = t + $tinyFrom,"
                    ' this._UIinventory9[12][this._DRI2] = addImgInst("CogSq_S0.png"), $$$,'
                    " engine.attachImageToActor(this._UIinventory9[12][this._DRI2], this.actor,"
                    " round(floor(t / $perColumn) * $_ + $_), $$$), $$$ }",
                ),
                holes={"tiny": Int(), "tinyFrom": Int(), "perColumn": Int()},
            ),
            "open": Pieces(
                anchor=Literal("FlagUnlock"),
                # A new account's board: the centre's slots open (-11), the rest shut.
                pieces=("if (FlagUnlock.length == 0) { for ($_ = 0; $_ > $_; ) { $open ? FlagUnlock.push(-11) : FlagUnlock.push(0) } }",),
                holes={"open": Ranges()},
            ),
        },
        flat=True,
    ),
    gives=FlagBoardRecord,
    place=Place("Construction"),
)
