"""One row of the Royal Guardian's resource table."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count


class RoyalResource(Model):
    """One resource node: where it sits on the map, what it yields, how much.

    The table carries no text, so every column is named from the code that
    draws the node and fills it.

    Keyed by position, which is the only identity it has.
    """

    index: Count
    #: Where the node is drawn on the map, across.
    map_x: Count = at(0)
    #: Where the node is drawn on the map, down.
    map_y: Count = at(1)
    #: `ResNodeQTYmax = 5 * this * 1.5 ** level * 5 ** floor(node / 20)`.
    base_capacity: Count = at(2)
    #: Which resource the node yields: its picture is `RGres{this}.png` and collecting
    #: adds to that resource's count. `-1` is a slot with no node.
    resource_type: Count = at(3)

    class Meta:
        width = 4
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.index}: {self.map_x}, {self.map_y}, {self.base_capacity}, {self.resource_type}"
