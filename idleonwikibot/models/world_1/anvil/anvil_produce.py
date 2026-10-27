"""One item the anvil can be set to produce."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, ShippedName


class AnvilProduce(Model):
    """What the anvil makes, how long it takes, and what it pays."""

    item: str = at(0)
    #: Seconds per unit at production speed 1.
    time: Count = at(1)
    level_requirement: Count = at(2)
    exp: Count = at(3)

    #: Position in the section, from 1, as the interface numbers them.
    slot: Count = 0
    #: The produced item's shipped name.
    display_name: ShippedName = None

    class Meta:
        width = 4
        match_on = "item"
        hide = ("slot",)

    def render(self) -> str:
        return str(self.display_name or self.item)
