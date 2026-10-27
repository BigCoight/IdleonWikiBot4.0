"""Farming seeds."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class FarmingSeed(Model):
    """One seed type.

    Source row, seven columns::

        BASIC  0  0  20  1  0.30  0.75
    """

    name: DisplayText = column(0)
    seed_id: Count = column(1)
    crop_id_min: Count = column(2)
    crop_id_max: Count = column(3)
    level_req: Count = column(4)
    next_crop_chance: Numeric = column(5)
    next_crop_decay: Numeric = column(6)

    class Meta:
        width = 7
        match_on = "name"
        hide = ("crop_id_max", "crop_id_min", "seed_id")

    def render(self) -> str:
        return self.name
