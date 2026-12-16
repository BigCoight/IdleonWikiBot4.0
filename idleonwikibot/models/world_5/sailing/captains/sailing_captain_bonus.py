"""CaptainBonus."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText


class SailingCaptainBonus(Model, WordsInBonus):
    """One CaptainBonus row."""

    min: Count = column(0)
    max: Count = column(1)
    filler: Count = column(2)
    bonus: DisplayText = column(3)

    class Meta:
        width = 4
