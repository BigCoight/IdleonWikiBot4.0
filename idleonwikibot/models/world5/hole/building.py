"""One villager building in the Hole."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric, Numeric


class HoleBuilding(Model):
    """A building: what it costs, and what it does.

    ``display_order`` comes from `HolesInfo[40]`, which the game's own logic
    annotates `BuildCost` and which holds the order the interface lists these in.
    """

    name: DisplayText = at(0)
    x1: Numeric = at(1)
    x2: Numeric = at(2)
    max_level: Count = at(3)
    #: The game's blank `f` on 81 of the 107 rows, which reads as no value.
    x3: MaybeNumeric = at(4)
    description: DisplayText = at(5)

    display_order: Count = 0

    class Meta:
        width = 6
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
