"""Refinery cycle costs."""

from __future__ import annotations

from models.base import Model
from models.common.component import Component
from models.types import DisplayText


class RefineryCost(Model):
    """What one refinery slot consumes per cycle.

    The row is not one component per column: columns 0-5 hold up to six item
    names and columns 6-11 the matching quantities, with ``Blank`` marking an
    unused slot. Column 12 names the slot.
    """

    name: DisplayText
    cost: list[Component] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
