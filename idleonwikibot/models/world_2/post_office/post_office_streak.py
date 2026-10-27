"""The bonus boxes one post office streak gives."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class PostOfficeStreak(Model):
    """The bonus boxes a completed order gives at a streak."""

    streak: Count
    #: Added to ``CurrenciesOwned.DeliveryBoxStreak`` when the order completes.
    bonus_boxes: Count

    class Meta:
        match_on = "streak"

    def render(self) -> str:
        return f"{self.streak}: +{self.bonus_boxes}"
