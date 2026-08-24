"""Prayers."""

from __future__ import annotations

from models.base import Model
from models.types import Count, DisplayText, Numeric


class Prayer(Model):
    """One prayer: a bonus paid for with a matching curse."""

    name: DisplayText
    id: Count
    bonus: DisplayText
    curse: DisplayText
    x1: Numeric
    x2: Numeric
    #: The soul the prayer is bought with, as an item name.
    soul: str
    cost_mult: Count
    unlock_zone: str
    unlock_wave: Count
    max_level: Count

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
