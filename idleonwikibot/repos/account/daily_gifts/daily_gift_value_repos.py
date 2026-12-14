"""The Daily Gifts rules' numbers on a fresh account: each reward's chance, each box's quantity,
each plushie level's copies, and the sets and levels open."""

from __future__ import annotations

from idleonwikibot.facts.account.daily_gifts.daily_gift_rules import DAILY_GIFT_RULES
from idleonwikibot.repos._core.declared import Valued, ValuedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.daily_gifts.daily_gift_row_repos import (
    DailyGiftBoxRepo,
    DailyGiftPlushieLevelRepo,
    DailyGiftRewardRepo,
)


class DailyGiftOddsRepo(ValuedRepo):
    """`RewardOdds(set, slot)`: a reward's chance in a gift box, before any gear is owned."""

    place = Place("Daily Gifts")
    valued = Valued(DAILY_GIFT_RULES, "RewardOdds", over=DailyGiftRewardRepo, terms=(("t", "set"), ("i", "slot")))


class DailyGiftQuantityRepo(ValuedRepo):
    """`RewardQTY(box)`: how many rewards a box type gives."""

    place = Place("Daily Gifts")
    valued = Valued(DAILY_GIFT_RULES, "RewardQTY", over=DailyGiftBoxRepo, terms=(("t", "box"),))


class DailyGiftLevelCopiesRepo(ValuedRepo):
    """`PlushieLvREQ(level)`: the copies a plushie level needs."""

    place = Place("Daily Gifts")
    valued = Valued(DAILY_GIFT_RULES, "PlushieLvREQ", over=DailyGiftPlushieLevelRepo, terms=(("t", "level"),))


class DailyGiftSetsOpenRepo(ValuedRepo):
    """`SetsAvailable`: how many sets the calendar draws from."""

    place = Place("Daily Gifts")
    valued = Valued(DAILY_GIFT_RULES, "SetsAvailable")


class DailyGiftTopLevelRepo(ValuedRepo):
    """`PlushieLvMax`: a plushie's top level."""

    place = Place("Daily Gifts")
    valued = Valued(DAILY_GIFT_RULES, "PlushieLvMax")
