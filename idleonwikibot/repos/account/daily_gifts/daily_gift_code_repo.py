"""The codes the Daily Gifts screen accepts."""

from __future__ import annotations

from idleonwikibot.models.account.daily_gifts.daily_gift_code import DailyGiftCode
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class DailyGiftCodeRepo(Repository[DailyGiftCode]):
    """`GiftCodes`, keyed by the code."""

    codes = Section(DailyGiftCode, "GiftCodes", position="position")
    place = Place("Daily Gifts")
