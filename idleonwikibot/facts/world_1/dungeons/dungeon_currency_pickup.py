"""Which multiplier a dropped dungeon credit and flurbo are picked up at.

A dropped item's pick-up multiplies its amount by the rule its kind names, then rounds the
fraction up with that chance::

    "DungCredits1" == this._DropType
        ? (this._DropAmount *= DungeonCalc("DungeonCredit_Bonus", 1), ...)
        : "DungCredits2" == this._DropType && (this._DropAmount *= DungeonCalc("DungeonCredit_Bonus2", 1), ...)
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world_1.dungeons.dungeon_currency_pickup import (
    DungeonCurrencyPickup,
)
from idleonwikibot.repos._core.places import Place

DUNGEON_CURRENCY_PICKUP = Fact(
    name="dungeon_currency_pickup",
    at=WHOLE_FILE,
    about="the rule a dropped dungeon credit and flurbo are multiplied by when picked up",
    read=Pieces(
        anchor=Literal("DungCredits2"),
        pieces=(
            "this._DropType == $credit ? (this._DropAmount *= DungeonCalc($creditRule, $creditArgument), $$$) : $$$",
            "this._DropType == $flurbo && (this._DropAmount *= DungeonCalc($flurboRule, $flurboArgument), $$$)",
        ),
        holes={"credit": Text(), "creditRule": Text(), "creditArgument": Int(),
               "flurbo": Text(), "flurboRule": Text(), "flurboArgument": Int()}),
    gives=DungeonCurrencyPickup,
    place=Place("Dungeons"),
)
