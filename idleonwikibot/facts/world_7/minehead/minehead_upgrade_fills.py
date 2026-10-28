"""What Mr Minehead's upgrades screen fills each upgrade's ``$`` with.

The screen lists the upgrades in their own order (place ``n`` on the page shows
``MineheadUPG[GenINFO[23] + n]``), draws ``{`` and ``}`` from the bonus, and then
fills ``$`` by the upgrade's row::

    1 == Math.round(GenINFO[23] + n) && (DT1 = replace(DT1, "$", "" + Math.round(1 + (UpgradeQTY(1) + 1 + ...)))),
    12 == Math.round(GenINFO[23] + n) && (DT1 = replace(DT1, "$", "1.0 1.2 1.4 ...".split(" ")[UpgradeQTY(12)] + "x")),
    26 == Math.round(GenINFO[23] + n) && (DT1 = replace(DT1, "$", "" + Math.round(1e4 * (1 - 1 / (1 + UpgradeQTY(26) / 100))) / 100)),

The record holds, per row, the expression at ``$``, the place written as the
row's number where an expression reads it; what it stands for (a curve of the
level, a word picked from a list by the level, or the player's best hit) is
decided by `repos.world7.minehead_upgrade_fill_repo`.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class MineheadUpgradeFillsRecord(Model):
    """The ``minehead_upgrade_fills`` record."""

    dollar: dict[str, str]


#: The screen's fills follow its read of the upgrade's description.
MINEHEAD_UPGRADE_FILLS = Fact(
    name="minehead_upgrade_fills",
    at=WHOLE_FILE,
    about="what Mr Minehead's upgrades screen fills each upgrade's $ with",
    read=Fills(anchor=Name("MineheadUPG"), start="CustomLists.h.MineheadUPG[$row][5]"),
    gives=MineheadUpgradeFillsRecord,
    place=Place("Minehead"),
)
