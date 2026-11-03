"""The Royal Armory upgrades the game's code reads by a written index.

An upgrade is read by its bonus, ``RoyalG("ArmoryUpgBonus", n, 0)``, or by its
level, ``RoyalG[2][n]``. The Armory's screen and a few rules read by a computed
index; those are not listed, so a row missing here is one no written read names.
Each place (``<behaviour>.<method>``) holding a read is listed too.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect, Method
from idleonwikibot.facts.shapes.holes import Code
from idleonwikibot.facts.shapes.values import rows, table
from idleonwikibot.models.world_6.royal_armory.royal_armory_reads import RoyalArmoryReads
from idleonwikibot.repos._core.places import Place


def _index(upgrade: str) -> int:
    return int(upgrade) if upgrade.isdigit() else -1


def _read(groups: Json) -> Record:
    """The rows read at a written index, and every place reading one."""
    written = {str(one["upgrade"]) for found in table(groups).values() for one in rows(found)}
    read: list[Json] = [int(one) for one in sorted(written, key=_index) if one.isdigit()]
    places: list[Json] = [str(one) for one in sorted(table(groups))]
    return {"read": read, "places": places}


ROYAL_ARMORY_READS = Fact(
    name="royal_armory_reads",
    at=WHOLE_FILE,
    about="the Royal Armory upgrades the code reads by a written index",
    read=Collect(
        ('RoyalG("ArmoryUpgBonus", $upgrade, 0)', "RoyalG[2][$upgrade]"),
        holes={"upgrade": Code()},
        anchor=(Literal("ArmoryUpgBonus"), Literal("RoyalG")),
        by=Method(),
        record=_read,
    ),
    gives=RoyalArmoryReads,
    place=Place("Royal Armory"),
)
