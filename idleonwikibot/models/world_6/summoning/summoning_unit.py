"""Summoning units."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, Numeric


class SummoningUnit(Model):
    """One summonable unit.

    Source row, nine columns, all numeric -- the game identifies these by
    position, so the repository keys them by index::

        23  7  17  4  1  8  5  1  1
    """

    height: Count = column(0)
    speed: Numeric = column(1)
    collision_radius: Count = column(2)
    quantity_text: Count = column(3)
    min_quantity: Count = column(4)
    max_quantity: Count = column(5)
    base_cost: Count = column(6)
    base_hp: Count = column(7)
    base_damage: Numeric = column(8)

    class Meta:
        width = 9

    def render(self) -> str:
        return f"unit hp={self.base_hp} dmg={self.base_damage}"
