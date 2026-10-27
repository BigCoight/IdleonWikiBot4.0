"""What the Royal Armory's descriptions are filled with, as the Armory screen computes it.

The screen draws each upgrade's text with ``{`` replaced by the upgrade's bonus
(its level times ``ArmoryUpg`` column 5), ``}`` by one plus that bonus in
hundredths, and ``$`` by a value computed per upgrade in a chain of branches
keyed by the upgrade's row::

    0==ROW && replace("$", RoyalG("ResNodes_LVUPbon"))
    1==ROW && replace("$", round(100 * (1 + RoyalG("OutpostPurifyBonus")/100)) / 100)
    ...
    68==ROW && (36==RoyalG[2][68] ? "None._You've_recruited_them_all!" :
                ["Commander","Knight","Priest"][DT2[level]] + "_for_World_" + DT3[level])

**A branch computes from constants held nowhere else**, in the ``RoyalG``
functions it calls (``UnitSpecEffect``, ``SupportEXP``, ``MarbleDrop`` ...).
This reads the rows the chain has a branch for and each constant a branch's
formula is built on; the formulas' shapes are the subject module's
(:mod:`subjects.royal_armory`), which states them.

Each constant is a piece of the canonical tree around ``"ArmoryUpgBonus"``
(:mod:`facts.shapes.pieces`), so a renamed receiver or loop variable reads the
same; a piece found nowhere, or found twice with different values, refuses.
**The rows are read in the chain alone**, the statements after the screen
reads the bonus it fills ``{`` with (:meth:`facts.shapes.fills.Fills.following`):
the same draw tests rows for other reasons before it, and its click handler
after.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.one.armory import ArmoryRows
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models.world_6.royal_armory.armory_fills import (
    ArmoryFills,
    MarbleDrops,
)

ARMORY_FILLS = Fact(
    name="armory_fills",
    at=WHOLE_FILE,
    about="what the Royal Armory's upgrade texts are filled with",
    read=ArmoryRows(),
    gives=ArmoryFills,
)


#: A kill rolls the Royal Marble of its map's world: ``MarbleDrop`` at
#: ``floor(map / span)``, times ``max(1, early - marbles found)``, and drops
#: the item named by the stem and that world.
MARBLE_DROPS = Fact(
    name="marble_drops",
    at=WHOLE_FILE,
    about="how a kill rolls a Royal Marble",
    read=Variants(tuple(
        Pieces(
            anchor=(Literal("MarbleDrop"),),
            pieces=(
                f'random.randomFloat() < {factor}RoyalG("MarbleDrop", floor(CurrentMap / $map_span), 0)'
                " * max(1, $early - RoyalG[3][5])",
                "DropSomething($item_stem + floor(CurrentMap / $map_span), $$$)",
            ),
            holes={"map_span": Int(), "early": Number(), "item_stem": Text(), **scale},
            record=lambda holes: {name: holes[name] for name in ("map_span", "early", "item_stem", "scale") if name in holes},
        )
        # The roll as written, then with a factor on it (1.20c to 1.21).
        for factor, scale in (("", {}), ("$scale * ", {"scale": Number()}))
    )),
    gives=MarbleDrops,
)
