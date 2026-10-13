"""Which Spelunking lore boss opens Farming's Medal seeds.

``FarmingStuffs("MedalSeedsAvailable")`` is
``Math.min(50, Spelunk("DoWeHaveLoreN1", 3, 0))``: 1 once the lore boss of
tunnel 3 is beaten (``Spelunk[0][3] >= 1``), and Medal seeds are planted from
then on.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world6.medal_seeds import MedalSeeds

MEDAL_SEEDS = Fact(
    name="medal_seeds",
    at=WHOLE_FILE,
    about="the Spelunking tunnel whose lore boss opens Farming's Medal seeds",
    read=Pieces(
        anchor=Literal("MedalSeedsAvailable"),
        pieces=('min($cap, Spelunk("DoWeHaveLoreN1", $tunnel, 0))',),
        holes={"cap": Int(1, 1000), "tunnel": Int(0, 100)},
    ),
    gives=MedalSeeds,
    publish=OneRow("medal_seeds", category="Worlds/6"),
)
