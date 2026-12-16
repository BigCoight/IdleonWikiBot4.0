"""A code the Daily Gifts screen accepts, and the text it shows once redeemed."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class DailyGiftCode(Model):
    """One row of `GiftCodes`: the code screen compares the nine letters typed with column 0, and
    lists a redeemed code's column 1."""

    position: Count
    code: str = column(0)
    reward: DisplayText = column(1)

    class Meta:
        show = ("code",)
        hide = ("position",)
        match_on = "code"

    def render(self) -> str:
        return self.code
