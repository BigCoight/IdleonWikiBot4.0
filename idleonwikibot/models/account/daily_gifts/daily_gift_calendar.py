"""The ``daily_gift_calendar`` record: the numbers of the game's day, week and daily draw."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class DailyGiftCalendar(Model):
    """The numbers `_customBlock_DailyGifts` builds its calendar from
    (:mod:`facts.account.daily_gifts.daily_gift_calendar`)."""

    #: `DayRNG(d)` is the fraction of `scale * sin(frequency * d)`.
    scale: Numeric
    frequency: Numeric
    #: The day is `floor((GlobalTime - day_start) / day_length)`, in seconds.
    day_start: Count
    day_length: Count
    #: The week starts on `week_length * floor((day + week_shift) / week_length) - week_shift`.
    week_length: Count
    week_shift: Count
    #: The box and skill types are at most this.
    most_type: Count
    #: The skill type draws `DayRNG(day + skill_shift)`.
    skill_shift: Count
