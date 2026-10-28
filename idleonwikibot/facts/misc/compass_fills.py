"""What the Wind Walker's Compass screen fills each upgrade's ``$`` with.

The screen draws an upgrade's text with ``{`` its bonus and ``}`` one plus that
in hundredths, and then fills ``$`` by the upgrade's index::

    2 == GenINFO[0] ? (... current element ...)
    : 4 == GenINFO[0] ? DT1 = replace(DT1, "$", "" + CommaNotation(1 / max(1e-7, Windwalker("TempestStoneDropChance", 0, 0))))
    ...
    : 36 == GenINFO[0] && (DT1 = replace(DT1, "$", "" + NotateNumber(100 * (1 - 1 / (1 + Windwalker("CompassBonus", 36, 0) / 100)), "Small")))

The record holds, per upgrade index, the expression the screen puts at ``$``.
**What it stands for is not decided here**: most read the player (a drop
chance, the current element, a stored count), one is the upgrade's own bonus
as a discount. A repository runs them (`repos.misc.compass_upgrade_fill_repo`).
Where a fill writes one of two texts by a test, the first is kept.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class CompassFillsRecord(Model):
    """The ``compass_fills`` record."""

    dollar: dict[str, str]


#: The screen's fills follow its ``}``: one plus the upgrade's bonus in hundredths.
COMPASS_FILLS = Fact(
    name="compass_fills",
    at=WHOLE_FILE,
    about="what the Compass screen fills each upgrade's $ with",
    read=Fills(anchor=Literal("CompassBonus"), start='Windwalker("CompassBonus", $upgrade, 0) / 100 + 1'),
    gives=CompassFillsRecord,
    place=Place("Compass"),
)
