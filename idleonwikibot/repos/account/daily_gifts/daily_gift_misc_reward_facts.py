"""The ``daily_gift_misc_reward`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.account.daily_gifts.daily_gift_misc_reward import (
    DAILY_GIFT_MISC_REWARD,
    DailyGiftMiscReward,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class DailyGiftMiscRewardFacts(OneRowFacts[DailyGiftMiscReward]):
    """``daily_gift_misc_reward``, published as one row: what a gift box's ``Misc`` reward gives."""

    source_fact = DAILY_GIFT_MISC_REWARD
    key = "daily_gift_misc_reward"
    place = Place("Daily Gifts")
