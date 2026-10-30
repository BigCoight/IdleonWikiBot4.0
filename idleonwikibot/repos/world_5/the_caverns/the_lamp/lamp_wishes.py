"""The Lamp's wishes, each with the bonuses its made count gives (``LampBonuses``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import BUFF_CAVERN_RULES
from idleonwikibot.models.world_5.the_caverns.the_lamp.lamp_wish import (
    LampWish,
    LampWishRow,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.declared import Answered
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class LampWishRepo(Repository[LampWish]):
    """``LampWishes`` in the Lamp's order, keyed by the wish's name."""

    rows = Section(LampWish, "LampWishes", position="index")
    place = Place("The Caverns", "The Lamp")
    row_key = "name"


class Lamp(Combined[LampWishRow]):
    """`LampWishRepo`'s wishes with the ``LampBonuses`` each one's made count moves, as ``bonuses``."""

    primary = LampWishRepo
    joins = (Join(Answered(BUFF_CAVERN_RULES, "LampBonuses", over=LampWishRepo, slot_by="index"),
                  rename={"answers": "bonuses"}),)
