"""What a map's portals need, and how crowded it gets."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count


class MapInfo(Model):
    """One entry of ``MapDetails``.

    Three lists per row. The first is the portal requirements -- one kill count
    per portal leaving the map, so a map with two exits has two numbers -- and
    the first value of the second is how many monsters the map holds at once.
    The rest of the second list is not declared.

    The third list is where the map's label sits on the world map: `x`, `y`,
    then a value the world map's draw list carries beside them, which has no
    established meaning and is not declared. `9999` in `x`
    and `y` is the game's mark for a map the world map does not show, and is
    published as `None`, not as a coordinate. The wiki's own area positions are
    these moved by hand, roughly (-60, -15); they are correlated, not equal.

    The section arrives as the real nested structure, so a single-portal row and
    a multi-portal one read the same way. A parser that flattens them differently
    needs a comment explaining the inconsistency.
    """

    id: Count
    portal_requirements: list[Count]
    max_on_screen: Count
    #: Where the world map places the map's label, or `None` for a map it does
    #: not show.
    world_map_label_x: Count | None = None
    world_map_label_y: Count | None = None

    class Meta:
        match_on = "id"

    def render(self) -> str:
        needs = ", ".join(str(value) for value in self.portal_requirements)
        return f"map {self.id}: portals {needs}"
