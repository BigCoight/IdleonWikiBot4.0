"""Statue."""

from __future__ import annotations

from models.base import Model, column
from models.types import Count, Numeric, TitleText


class StatueData(Model):
    """One row of the game's StatueInfo data."""

    name: TitleText = column(0)
    effect: TitleText = column(1)
    dk: Count = column(2)
    bonus: Numeric = column(3)

    class Meta:
        width = 4
