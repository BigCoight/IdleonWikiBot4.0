"""One piece of fishing tackle."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, ShippedName


class FishingToolkit(Model):
    """A weight or a line, and what it does at each fishing depth.

    Source row, eight columns::

        Iron_Hook  3  2  0  0  0  3  1

    The four depth columns are the four fishing zones in order; the last three
    are flat bonuses. Nothing in the row says which piece of tackle it is -- that
    comes from which of the section's two groups it sits in and where.
    """

    name: DisplayText = column(0)
    depth1: Count = column(1)
    depth2: Count = column(2)
    depth3: Count = column(3)
    depth4: Count = column(4)
    fishing_exp: Count = column(5)
    fishing_speed: Count = column(6)
    fishing_power: Count = column(7)

    #: The tackle item's shipped name -- `Weight1` is `Wormie Weight`. `None`
    #: for the two slots the game ships no item for.
    display_name: ShippedName = None

    class Meta:
        width = 8
        match_on = "name"

    def render(self) -> str:
        return self.name
