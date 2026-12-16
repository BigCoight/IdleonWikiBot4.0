"""The Daily Gifts sets."""

from __future__ import annotations

from idleonwikibot.models.account.daily_gifts.daily_gift_set import DailyGiftSet
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class DailyGiftSetRepo(Repository[DailyGiftSet]):
    """`GiftsSets`, keyed by the set's position (the skill the calendar's `Calendar_GiftSkillType` names)."""

    sets = Section(DailyGiftSet, "GiftsSets", position="set")
    place = Place("Daily Gifts")
