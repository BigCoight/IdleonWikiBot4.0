"""What two of Bubba's upgrade texts are filled with, as ``_customBlock_Bubbastuff`` computes them.

    "DailyPetting":              Math.ceil(Log2(level) + Math.min(level, 3))
    "DailyPet_HappinessFromUpg": (Math.min(1, B) + B/(B + 200)*2) * ...   (B the upgrade's bonus)

so Happi Boi's pats are ``log2(level) + min(level, pats_cap)`` rounded up, and
Buyer Grin's Happiness per upgrade is ``min(1, B) + happiness_most * B /
(B + happiness_half)``. The screen draws ``$`` as a discount for the upgrades
at ``discounts``::

    4==this._GenINFO[151]||18==this._GenINFO[151]||26==this._GenINFO[151] ? replace("$", 1 - 1/(1 + B/100)) : ...
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Cases, Number
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model

#: The bonus of the upgrade Buyer Grin's Happiness grows with.
BONUS = 'Bubbastuff("TotUpgBonus", 5, 0)'


def _record(holes: dict[str, Any]) -> Record:
    """``{"pats_cap", "happiness_half", "happiness_most", "discounts"}``."""
    return {
        "pats_cap": holes["pats_cap"],
        "happiness_half": holes["happiness_half"],
        "happiness_most": holes["happiness_most"],
        "discounts": sorted(holes["discounts"]),
    }


class BubbaFillsRecord(Model):
    """The ``bubba_fills`` record."""

    pats_cap: float
    happiness_half: float
    happiness_most: float
    discounts: list[int]


BUBBA_FILLS = Fact(
    name="bubba_fills",
    at=WHOLE_FILE,
    about="what Happi Boi's and Buyer Grin's texts are filled with",
    read=Pieces(
        anchor=Literal("DailyPetting"),
        pieces=(
            Same('ceil(Log2(Bubbastuff("RealLV", 1, 0)) + min(Bubbastuff("RealLV", 1, 0), $pats_cap))'),
            Same(f"min(1, {BONUS}) + {BONUS} / ({BONUS} + $happiness_half) * $happiness_most"),
            Same(
                '$discounts ? $_ = $_.replace($_, "$", "" + floor(1e4 * (1 - 1 / (1 + '
                'Bubbastuff("TotUpgBonus", this._GenINFO[151], 0) / 100))) / 100) : $_'
            ),
        ),
        holes={
            "pats_cap": Number(0, 1000),
            "happiness_half": Number(0, 1e6),
            "happiness_most": Number(0, 1e6),
            "discounts": Cases(),
        },
        record=_record,
    ),
    gives=BubbaFillsRecord,
)
