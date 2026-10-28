"""What killing the Parchment monster drops, by the killer's class.

The kill handler, on a monster whose type is ``monster``::

    CharacterClass == 16 ? RoyalG("ParchmentDrop") > random() && DropSomething("RGenh", floor(1 + RoyalG("ParchmentDouble")), ...)
                         : DropSomething("RGenhB", 1, ...)

with ``RoyalG``'s ``"ParchmentDrop"`` the chance (``0.001`` before the Royal
Armory upgrade that raises it) and ``"ParchmentDouble"`` upgrade
``double_row``'s bonus over 100.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, Int, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world_6.royal_armory.royal_parchment_drops import (
    RoyalParchmentDrops,
)
from idleonwikibot.repos._core.places import Place

ROYAL_PARCHMENT_DROPS = Fact(
    name="royal_parchment_drops",
    at=WHOLE_FILE,
    about="what killing the Parchment monster drops, for the Royal Guardian and for every other class",
    read=Pieces(
        anchor=(Literal("RGenhB"), Literal("ParchmentDouble")),
        pieces=(
            '$_._MonsterType == $monster && (CharacterClass == $royal_class ? RoyalG("ParchmentDrop", 0, 0) > '
            'random.randomFloat() && DropSomething($item, floor(RoyalG("ParchmentDouble", 0, 0) + 1), $$$) '
            ": DropSomething($other_item, $other_quantity, $$$))",
            'if ($_ == "ParchmentDrop") { return $_ >= 1 ? $_ : $chance }',
            'if ($_ == "ParchmentDouble") { return RoyalG("ArmoryUpgBonus", $double_row, 0) / 100 }',
        ),
        holes={
            "monster": Text(), "royal_class": Int(), "item": Text(), "chance": Chance(),
            "double_row": Int(), "other_item": Text(), "other_quantity": Int(),
        },
    ),
    gives=RoyalParchmentDrops,
    place=Place("Royal Armory"),
)
