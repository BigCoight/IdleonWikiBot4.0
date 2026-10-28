"""What the It's Your Birthday! talent drops, from its ``"Gift"`` animation."""

from __future__ import annotations

from idleonwikibot.facts.events.birthday_gift import BIRTHDAY_GIFT
from idleonwikibot.models.events.birthday_gift_drop import BirthdayGiftDrop
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The draw runs from 0 to this.
DRAW = bot_parameter(100.0, why="a bound, step or probe of the bot's own search, not a value of the game")


class BirthdayGiftDropFacts(Repository[BirthdayGiftDrop]):
    """`_customblocks.birthday_gift`, one row per item in the code's order, keyed by item.

    The draw is ``randomFloatBetween(0, 100)``: an item's chance is its band's
    width over 100, the last band running to 100.
    """

    place = Place("Events")

    def build(self) -> None:
        found = self.fact(BIRTHDAY_GIFT)
        if found is None:
            return
        floor = 0.0
        for band in found.bands:
            top = DRAW if band.below is None else float(band.below)
            self.add(band.item, BirthdayGiftDrop(
                item=band.item, chance=(top - floor) / DRAW, below=band.below,
                double_chance=float(found.double_below) / DRAW, double_times=found.double_times,
                talent=found.talent,
            ))
            floor = top
