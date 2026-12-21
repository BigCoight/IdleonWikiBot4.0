"""A code one build holds, as a build's section and its history record read it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import DisplayText


class DailyGiftCodeHeld(Model):
    """One row of `GiftCodes`: the code typed and the text shown once it is redeemed."""

    code: str = column(0)
    reward: DisplayText = column(1)

    class Meta:
        match_on = "code"

    def render(self) -> str:
        return self.code
