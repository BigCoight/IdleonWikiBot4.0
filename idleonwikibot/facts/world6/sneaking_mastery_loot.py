"""The sneaking loot a Sneak Mastery rank adds to the floors.

The floors' loot lists are ``NinjaInfo[12 + floor]``, item id and chance
alternating. The game adds more to them when it loads, inside
``_customBlock_changemonsterDEF``, once the account's Sneak Mastery rank
(an ``OptionsListAccount`` slot) is high enough::

    1<=c.asNumber(G("OptionsListAccount")[231])&&(
        14>CL.NinjaInfo[13].length&&(e=CL.NinjaInfo[13],t=CL.NinjaInfo[13].length-2,
            e.splice(t,0,"NjGem0"),e=CL.NinjaInfo[13],t=...,e.splice(t,0,"0.08")),
        ...,
        0<m._customBlock_Thingies("hasClassTypeN",29,0)&&(... "NjGem6" ... "0.08" ...))

so each item is a ``splice`` of its id and then of its chance into one list, under
a rank test and, for some, a test that a character of one class is on the
account. Every rank test reads the same account slot.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.facts import Block, Fact
from idleonwikibot.facts.shapes.gathered import Spelled
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.inside import Every
from idleonwikibot.facts.shapes.join import Read
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Loot(Model):
    """One of ``SneakingMasteryLootRecord.loot``."""

    rank: int
    list_: int = Field(alias='list')
    item: str
    class_type: int | None
    chance: float


class SneakingMasteryLootRecord(Model):
    """The ``sneaking_mastery_loot`` record."""

    rank_slot: int
    loot: list[Loot]


SNEAKING_MASTERY_LOOT = Fact(
    name="sneaking_mastery_loot",
    at=Block("changemonsterDEF"),
    about="the items a Sneak Mastery rank adds to the sneaking floors' loot, with their chances",
    read=Read(Every(
        "$_.NinjaInfo[$list].splice($_, 0, $item), $_.NinjaInfo[$list].splice($_, 0, $chance)",
        {"rank_slot": Int(), "rank": Int(), "list": Int(), "item": Text(), "class_type": Int(), "chance": Spelled()},
        tests=(("OptionsListAccount[$rank_slot] >= $rank", {"rank_slot": Int(), "rank": Int()}),),
        optional=(('Thingies("hasClassTypeN", $class_type, 0) > 0', {"class_type": Int()}),),
        shared=("rank_slot",),
        into="loot",
        # An item spliced with no chance after it refuses.
        covers=("$_.NinjaInfo[$_].splice($_, 0, $value)", "value"),
    )),
    gives=SneakingMasteryLootRecord,
    place=Place("Sneaking"),
)
