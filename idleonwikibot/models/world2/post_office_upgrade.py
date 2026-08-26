"""One of the three bonuses a post office box offers."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import DisplayText, Numeric


class PostOfficeUpgrade(Model):
    """One of the three bonuses a post office box offers."""

    bonus: DisplayText
    x1: Numeric
    x2: Numeric
    func: str
    bonus_key: str
    # Thresholds are fractional: 24.9, 99.9.
    investment_req: Numeric

    class Meta:
        match_on = "bonus"

    def render(self) -> str:
        return self.bonus
