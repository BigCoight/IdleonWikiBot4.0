"""The Daily Gifts rules: the calendar, a gift box's rewards and the plushie levels."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

DAILY_GIFT_RULES = rules_fact(
    "daily_gift_rules", "DailyGifts",
    ("DayRNG", "SetsAvailable", "Calendar_CurrentDay", "Calendar_RootDay", "Calendar_GiftBoxType",
     "Calendar_GiftSkillType", "RewardQTY", "RewardOdds", "PlushieLvMax", "PlushieLvREQ", "BonusQtyTOTAL"),
    "the Daily Gifts calendar, what a gift box holds and the plushie levels",
    place=Place("Daily Gifts"),
)
