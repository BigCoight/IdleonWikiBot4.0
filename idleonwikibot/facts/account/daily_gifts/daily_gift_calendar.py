"""The Daily Gifts calendar's numbers: the game's day, its week, and each day's draw.

The game numbers a day from its clock (``TimeAway.h.GlobalTime``, in seconds) and draws each day's
gift from that number with a hash of its own::

    Calendar_CurrentDay = floor((GlobalTime - dayStart) / dayLength)
    Calendar_RootDay    = weekLength * floor((day + weekShift) / weekLength) - weekShift
    DayRNG(d)           = fract(scale * sin(frequency * d))
    Calendar_GiftBoxType(d)   = min(floor(DayRNG(round(d)) * SetsAvailable), mostType)
    Calendar_GiftSkillType(d) = min(floor(DayRNG(round(d + skillShift)) * SetsAvailable), mostType)

The record holds these numbers, read from ``_customBlock_DailyGifts``; the wiki's calendar runs the
same steps on them.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.account.daily_gifts.daily_gift_calendar import DailyGiftCalendar
from idleonwikibot.repos._core.places import Place

DAILY_GIFT_CALENDAR = Fact(
    name="daily_gift_calendar",
    at=Block("DailyGifts"),
    about="the Daily Gifts calendar's day, week and daily draw",
    read=Pieces(
        pieces=(
            "$scale * sin($frequency * t) - floor($scaleAgain * sin($frequencyAgain * t))",
            "floor((TimeAway.h.GlobalTime - $dayStart) / $dayLength)",
            "$weekLength * floor((DailyGifts(\"Calendar_CurrentDay\", 0, 0) + $weekShift) / $weekAgain) - $shiftAgain",
            "min(floor(DailyGifts(\"DayRNG\", round(t), 0) * DailyGifts(\"SetsAvailable\", 0, 0)), $mostType)",
            "min(floor(DailyGifts(\"DayRNG\", round(t + $skillShift), 0) * DailyGifts(\"SetsAvailable\", 0, 0)),"
            " $mostAgain)",
        ),
        holes={
            "scale": Number(), "frequency": Number(), "scaleAgain": Number(), "frequencyAgain": Number(),
            "dayStart": Int(), "dayLength": Int(), "weekLength": Int(), "weekShift": Int(), "weekAgain": Int(),
            "shiftAgain": Int(), "mostType": Int(), "skillShift": Int(), "mostAgain": Int(),
        },
        agree=(("scale", "scaleAgain"), ("frequency", "frequencyAgain"), ("weekLength", "weekAgain"),
               ("weekShift", "shiftAgain"), ("mostType", "mostAgain")),
    ),
    gives=DailyGiftCalendar,
    place=Place("Daily Gifts"),
)
