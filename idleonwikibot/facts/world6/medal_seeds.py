"""Which Spelunking lore boss opens Farming's Medal seeds.

``FarmingStuffs("MedalSeedsAvailable")`` is
``Math.min(50, Spelunk("DoWeHaveLoreN1", 3, 0))``: 1 once the lore boss of
tunnel 3 is beaten (``Spelunk[0][3] >= 1``), and Medal seeds are planted from
then on. The seed picker checks the Farming level for the first seeds only::

    for (t = 0; 6 > t; ) { ... Lv0[16] >= SeedInfo[n][4] && (FarmUpg[0] = n, ...) }
    FarmingStuffs("MedalSeedsAvailable", 0, 0) >= 1 && ... && (FarmUpg[0] = 6, ...)

so the Medal seed (6) waits on the lore boss alone: its row's level is not read.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world_6.farming.medal_seeds import MedalSeeds
from idleonwikibot.repos._core.places import Place

MEDAL_SEEDS = Fact(
    name="medal_seeds",
    at=WHOLE_FILE,
    about="the Spelunking tunnel whose lore boss opens Farming's Medal seeds",
    read=Pieces(
        anchor=Literal("MedalSeedsAvailable"),
        pieces=(
            'min($cap, Spelunk("DoWeHaveLoreN1", $tunnel, 0))',
            "for (t = 0; $levelled > t; ) { if (n = t++, $$$) {"
            " Lv0[16] >= CustomLists.h.SeedInfo[n][4] && (FarmUpg[0] = n, this._GenINFO[54] = 0); break } }",
            'FarmingStuffs("MedalSeedsAvailable", 0, 0) >= 1 && $$$ && (FarmUpg[0] = $medal, this._GenINFO[54] = 0)',
        ),
        holes={"cap": Int(1, 1000), "tunnel": Int(0, 100), "levelled": Int(1, 100), "medal": Int(0, 100)},
    ),
    gives=MedalSeeds,
    publish=OneRow("medal_seeds", place=Place("Farming")),
)
