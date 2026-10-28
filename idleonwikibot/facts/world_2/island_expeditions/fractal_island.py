"""Fractal Island's bonuses and the hours each one needs, from the island's screen.

The island's screen pushes its eight bonuses' texts, then the hours on the
island each opens at, then fills ``DNSM.FracIsBn``::

    this._DL1=[],this._DL1.push("1_in_100000_chance_for_Trophy..."),...,this._GenINFO.push(this._DL1),
    this._DL1=[],this._DL1.push(24),this._DL1.push(200),...,this._GenINFO.push(this._DL1),
    ... OptionsListAccount[184] >= GenINFO[25][r] ... DNSM.FracIsBn = this._DL1

``RandomEvent("FractalIslandBonus", t)`` is ``FracIsBn[t]``: 1 once the
island's hours reach bonus ``t``'s.

The hours list is the one the filling loop compares the island's hours with,
and the one the screen tests before drawing a bonus's text; the texts are the
list it then draws. Each is read as the screen's push (:mod:`core.extract.pushed`).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name, Screen
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.record import Columns
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class FractalIslandBonusRecord(Model):
    """One bonus of the island: the game's text and the hours on the island it opens at."""

    text: str
    hours: float


class FractalIslandRecord(Model):
    """The ``fractal_island`` record."""

    bonuses: list[FractalIslandBonusRecord]


FRACTAL_ISLAND = Fact(
    name="fractal_island",
    at=WHOLE_FILE,
    about="Fractal Island's bonuses and the hours on the island each opens at",
    read=Pieces(
        anchor=Screen((Name("FracIsBn"),)),
        pieces=(
            # The screen draws a bonus's text once its hours are reached...
            'OptionsListAccount[184] >= this._GenINFO[$hours][n] ? this._DT1 = "" + this._GenINFO[$texts][n] : $_',
            # ...and fills the bonuses' states from the same hours.
            "OptionsListAccount[184] >= this._GenINFO[$hours][$_] ? this._DL1.push(1) : this._DL1.push(0)",
        ),
        holes={"hours": Pushed(real=True), "texts": Pushed()},
        layout={"bonuses": Columns({"text": "texts", "hours": "hours"})},
    ),
    gives=FractalIslandRecord,
    place=Place("Island Expeditions"),
)
