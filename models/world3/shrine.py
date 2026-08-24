"""Shrine."""

from __future__ import annotations

from models.base import Model, column
from models.types import Count, DisplayText, Numeric


class Shrine(Model):
    """One row of the game's ShrineInfo data."""

    name: DisplayText = column(0)
    desc: DisplayText = column(1)
    base_bonus: Numeric = column(2)
    increment: Numeric = column(3)
    misc: Count = column(4)

    class Meta:
        width = 5
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
