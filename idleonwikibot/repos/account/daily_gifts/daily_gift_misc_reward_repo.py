"""What a gift box's ``Misc`` reward gives, each outcome named: an item by its item, a count no item
holds by ``arcade_currencies``' name for its counter."""

from __future__ import annotations

from idleonwikibot.facts.account.daily_gifts.daily_gift_misc_reward import (
    DAILY_GIFT_MISC_REWARD,
)
from idleonwikibot.models._core.currency import Currency
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.account.daily_gifts.daily_gift_rows import DailyGiftMiscDraw
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_overrides import arcade_currency

#: The row's key: the reward's own word.
MISC = "Misc"


class DailyGiftMiscRewardRepo(Repository[DailyGiftMiscDraw]):
    """One row: the ``Misc`` reward's two outcomes. A counter ``arcade_currencies`` does not name is a problem."""

    place = Place("Daily Gifts")

    def build(self) -> None:
        drawn = self.fact(DAILY_GIFT_MISC_REWARD)
        if drawn is None:
            return
        second = arcade_currency(drawn.second_counter)
        if second is None:
            self.version.problem(f"arcade_currencies names no counter {drawn.second_counter}, which the Misc reward's"
                                 f" {drawn.second} adds to")
            return
        self.add(MISC, DailyGiftMiscDraw(
            chance=drawn.chance, first=Currency(item=ItemId(drawn.first)), first_least=drawn.first_least,
            first_most=drawn.first_most, second=second.currency, second_least=drawn.second_least,
            second_most=drawn.second_most))
