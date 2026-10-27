"""Refinery cycle costs."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.types import DisplayText, ShippedName


class RefineryCost(Model):
    """What one refinery slot consumes per cycle.

    The row is not one component per column: columns 0-5 hold up to six item
    names and columns 6-11 the matching quantities, with ``Blank`` marking an
    unused slot. Column 12 names the slot.
    """

    name: DisplayText
    cost: list[Component] = []
    #: The salt this slot refines, by its shipped name -- `Refinery1` is
    #: `Redox Salts`. `name` above is the internal id.
    display_name: ShippedName = None


    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
