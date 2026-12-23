"""A code as the history file holds it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.account.daily_gifts.daily_gift_code_held import (
    DailyGiftCodeHeld,
)


class DailyGiftCodeRecord(Model):
    """One row of `GiftCodes` as a build's record keeps it, as the game wrote it."""

    row: list[str]

    def held(self) -> DailyGiftCodeHeld:
        """The row read as the code screen reads it."""
        return DailyGiftCodeHeld.from_row(self.row)
