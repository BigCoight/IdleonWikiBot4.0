"""Where the game's code reads each Spelunking shop upgrade's bonus, ``Spelunk("ShopUpgBonus", n, 0)``.

Only reads at a written index are listed, each with the places holding it.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect, Method
from idleonwikibot.facts.shapes.holes import Code
from idleonwikibot.facts.shapes.values import rows, table
from idleonwikibot.models.world_7.spelunking.spelunking_shop.spelunking_shop_reads import (
    SpelunkingShopReads,
)
from idleonwikibot.repos._core.places import Place


def _reads(groups: Json) -> Record:
    reads: dict[str, set[str]] = {}
    for place, found in table(groups).items():
        for one in rows(found):
            if (upgrade := str(one["upgrade"])).isdigit():
                reads.setdefault(upgrade, set()).add(place)
    ordered: dict[str, Json] = {key: list[Json](sorted(reads[key])) for key in sorted(reads, key=int)}
    return {"reads": ordered}


SPELUNKING_SHOP_READS = Fact(
    name="spelunking_shop_reads",
    at=WHOLE_FILE,
    about="where the code reads each Spelunking shop upgrade's bonus",
    read=Collect(
        'Spelunk("ShopUpgBonus", $upgrade, 0)',
        holes={"upgrade": Code()},
        anchor=Literal("ShopUpgBonus"),
        by=Method(),
        record=_reads,
    ),
    gives=SpelunkingShopReads,
    place=Place("Spelunking", "Spelunking Shop"),
)
