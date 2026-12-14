"""The Daily Gifts plushies."""

from __future__ import annotations

from idleonwikibot.models.account.daily_gifts.daily_gift_plushie import DailyGiftPlushie
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class DailyGiftPlushieRepo(Repository[DailyGiftPlushie]):
    """`GiftsPlushies`, keyed by position: a set's `PlushieN` reward is plushie N."""

    plushies = Section(DailyGiftPlushie, "GiftsPlushies", position="plushie")
    place = Place("Daily Gifts")
