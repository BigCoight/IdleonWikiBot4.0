"""What a gift box's ``Misc`` reward gives, each outcome named: an item by its item, a count no item
holds by ``arcade_currencies``' name for its counter."""

from __future__ import annotations

from idleonwikibot.facts.account.daily_gifts.daily_gift_misc_reward import (
    DAILY_GIFT_MISC_REWARD,
)
from idleonwikibot.models._core.currency import Currency
from idleonwikibot.models.account.daily_gifts.daily_gift_rows import DailyGiftMiscDraw
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.world_2.arcade.arcade_overrides import arcade_currency

#: The row's key: the reward's own word.
MISC = "Misc"


class DailyGiftMiscRewardRepo(Repository[DailyGiftMiscDraw]):
    """One row: the ``Misc`` reward's two outcomes. A counter ``arcade_currencies`` does not name is a problem."""

    place = Place("Daily Gifts")

    known_items: ItemRepo

    def build(self) -> None:
        drawn = self.fact(DAILY_GIFT_MISC_REWARD)
        if drawn is None:
            return
        second = arcade_currency(drawn.second_counter)
        if second is None:
            self.version.problem(f"arcade_currencies names no counter {drawn.second_counter}, which the Misc reward's"
                                 f" {drawn.second} adds to")
            return
        names = [self._named(Currency(item=drawn.first)), self._named(second.currency)]
        if None not in names:
            self.add(MISC, drawn.drawn(second.currency, " or ".join(str(one) for one in names)))

    def _named(self, currency: Currency) -> str | None:
        """The currency's name in the game, its item's where it is an item; None, a problem, where no item is."""
        if not currency.item:
            return currency.name
        found = self.known_items.get(currency.item)
        if found is None:
            self.version.problem(f"the Misc reward's {currency.item} is not an item of the build")
            return None
        return found.render()
