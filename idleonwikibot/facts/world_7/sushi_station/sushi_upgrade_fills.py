"""What the Sushi Station's Upgrades screen fills each upgrade's ``$`` with.

The screen draws an upgrade's text with ``{`` its bonus (so much per level) and
``}`` one plus that in hundredths, and then fills ``$`` row by row, by the
upgrade's own row in ``SushiUPG``::

    D.contains("2 3 4 5 9 10 11 12".split(" "), ROW) && (DT1 = replace(DT1, "$", ...)),
    ...
    6 == asNumber(ROW) && (DT1 = replace(DT1, "$", "" + Math.round(SushiStuff("MaxCookTier", 0, 0) + 1))),
    36 == asNumber(ROW) && (DT1 = replace(DT1, "$", "" + Math.round(1e4 * (1 - 1 / (1 + SushiStuff("UpgradeQTY", 36, 0) / 100))) / 100)),

where ``ROW`` is ``Research[32][slot]``, the upgrade's row. The screen is read
by the fills shape (:mod:`facts.shapes.fills`), as the Jelly Operator's
upgrades screen is; the record holds, per row, the expression the screen puts
at ``$`` with ``ROW`` written as the row's number
(`repos.world7.sushi_upgrade_fills_repo` runs them).

**What an expression stands for is not decided here**: some read only the
upgrade's level, some the station's state. A row the screen does not fill
has no entry, and its ``$`` is not a number the game draws.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class SushiUpgradeFillsRecord(Model):
    """The ``sushi_upgrade_fills`` record."""

    dollar: dict[str, str]


#: The screen's fills follow its read of the upgrade's description.
SUSHI_UPGRADE_FILLS = Fact(
    name="sushi_upgrade_fills",
    at=WHOLE_FILE,
    about="what the Sushi Station's Upgrades screen fills each upgrade's $ with",
    read=Fills(anchor=Name("SushiUPG"), start="CustomLists.h.SushiUPG[$row][5]"),
    gives=SushiUpgradeFillsRecord,
    place=Place("Sushi Station"),
)
