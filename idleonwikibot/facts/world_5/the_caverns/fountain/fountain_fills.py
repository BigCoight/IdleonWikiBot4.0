"""What the Fountain's upgrade screen fills each upgrade's ``$`` with, per water.

The screen draws the upgrade under the mouse (``GenINFO[267]``) of the water
on show (``Holes[11][80]``: 0, 1 or 2) with ``{`` its bonus and ``}`` one plus
that in hundredths, then fills ``$`` in three branches, one per water::

    0 == Holes[11][80] ? ( ... 8 == GenINFO[267] && (DT1 = replace(DT1, "$", "" + Math.round(1e4 * Holes2("Fount_CurrencyKEEP")) / 100)), ... )
    : 1 == Holes[11][80] ? ( ... 9 == GenINFO[267] && (DT1 = replace(DT1, "$", "" + Math.round(100 * Holes2("Fount_RoyalMulti")) / 100)), ... )
    : 2 == Holes[11][80] && ( ... )

The record holds, per water and upgrade, the expression at ``$``
(``{"dollar": {"0:8": ...}}``), read by the fills shape
(:mod:`facts.shapes.fills`); `repos.world5.hole.fountain_upgrade_fill_repo`
runs them.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class FountainFillsRecord(Model):
    """The ``fountain_fills`` record."""

    dollar: dict[str, str]


#: The screen's fills follow its ``}``: one plus the upgrade's bonus in
#: hundredths, for the water on show and the upgrade under the mouse.
FOUNTAIN_FILLS = Fact(
    name="fountain_fills",
    at=WHOLE_FILE,
    about="what the Fountain's upgrade screen fills each upgrade's $ with",
    read=Fills(
        anchor=Literal("Fountain_BonTOT"),
        start='Holes2("Fountain_BonTOT", $water, $upgrade) / 100 + 1',
    ),
    gives=FountainFillsRecord,
    place=Place("The Caverns", "Fountain"),
)
