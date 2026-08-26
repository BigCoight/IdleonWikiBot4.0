"""Post office box upgrades."""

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


class PostOfficeBox(Model):
    """One post office box and its three upgrades.

    The row interleaves them: upgrade *i* takes its numbers from columns
    ``i * 4 + 1`` through ``i * 4 + 4``, its key from ``16 + i``, and its
    investment requirement from ``12 + i`` -- except the first, which is free.
    """

    name: DisplayText
    bonuses: list[PostOfficeUpgrade] = []
    max_level: Numeric

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
