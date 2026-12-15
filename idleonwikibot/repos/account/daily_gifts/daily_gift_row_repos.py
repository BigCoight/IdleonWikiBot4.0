"""The rows the Daily Gifts rules run on, each from what the game holds for it."""

from __future__ import annotations

from idleonwikibot.facts.account.daily_gifts.daily_gift_calendar import (
    DAILY_GIFT_CALENDAR,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_rows import (
    DailyGiftBox,
    DailyGiftPlushieLevel,
    DailyGiftReward,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KEY_PARTS
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.daily_gifts.daily_gift_plushie_repo import (
    DailyGiftPlushieRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_set_repo import DailyGiftSetRepo


class DailyGiftRewardRepo(Repository[DailyGiftReward]):
    """Each set's rewards in `RewardOdds` order (`DailyGiftSet.rewards`), keyed `set:slot`."""

    sets: DailyGiftSetRepo
    place = Place("Daily Gifts")

    def build(self) -> None:
        for _key, gift_set in self.sets.items():
            for slot in range(len(gift_set.rewards())):
                self.add(f"{gift_set.set}{KEY_PARTS}{slot}", DailyGiftReward(set=gift_set.set, slot=slot))


class DailyGiftBoxRepo(Repository[DailyGiftBox]):
    """The box types the calendar draws: 0 to its most type (`daily_gift_calendar`)."""

    place = Place("Daily Gifts")

    def build(self) -> None:
        calendar = self.fact(DAILY_GIFT_CALENDAR)
        if calendar is None:
            return
        for box in range(calendar.most_type + 1):
            self.add(str(box), DailyGiftBox(box=box))


class DailyGiftPlushieLevelRepo(Repository[DailyGiftPlushieLevel]):
    """Each plushie's levels the game reads (columns 5 to 5 + `PlushieLvMax`), keyed `plushie:level`."""

    plushies: DailyGiftPlushieRepo
    place = Place("Daily Gifts")

    def build(self) -> None:
        for _key, plushie in self.plushies.items():
            for level, bonus in enumerate((plushie.level_0, plushie.level_1, plushie.level_2)):
                self.add(f"{plushie.plushie}{KEY_PARTS}{level}",
                         DailyGiftPlushieLevel(plushie=plushie.plushie, level=level, bonus=bonus))
