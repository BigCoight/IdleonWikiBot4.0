"""What the Jelly Operator's upgrades screen fills each upgrade's ``$`` with.

The screen draws its upgrades the way the Sushi Station's does (``JellyUPG``,
listed through ``Research[44]``), so it is read by the same fills shape
(:mod:`facts.shapes.fills`). Its ``$`` fills are of both kinds: the upgrade's
own level (``VirusesAllowed``, ``1 + UpgradeQTY(17)``, the discount
``100 * (1 - 1 / (1 + UpgradeQTY(34) / 100))``) and the operation's state (slots
left to buy, the EXP and Bloodcell multipliers, the daily Bloodcells).
`repos.world7.jelly_upgrade_fill_repo` tells them apart by running them.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class JellyUpgradeFillsRecord(Model):
    """The ``jelly_upgrade_fills`` record."""

    dollar: dict[str, str]


#: The screen's fills follow its read of the upgrade's description.
JELLY_UPGRADE_FILLS = Fact(
    name="jelly_upgrade_fills",
    at=WHOLE_FILE,
    about="what the Jelly Operator's upgrades screen fills each upgrade's $ with",
    read=Fills(anchor=Name("JellyUPG"), start="CustomLists.h.JellyUPG[$row][5]"),
    gives=JellyUpgradeFillsRecord,
    place=Place("Jelly Operation"),
)
