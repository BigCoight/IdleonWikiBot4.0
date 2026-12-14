"""The ``daily_gift_calendar`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.account.daily_gifts.daily_gift_calendar import (
    DAILY_GIFT_CALENDAR,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_calendar import DailyGiftCalendar
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class DailyGiftCalendarFacts(OneRowFacts[DailyGiftCalendar]):
    """``daily_gift_calendar``, published as one row: the numbers of the game's day, week and daily draw."""

    source_fact = DAILY_GIFT_CALENDAR
    key = "daily_gift_calendar"
    place = Place("Daily Gifts")
