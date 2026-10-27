"""What a map's portals need, and how crowded it gets."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Flag


class MapInfo(Model):
    """One entry of ``MapDetails``.

    Three lists per row. The first is the portal requirements -- one kill count
    per portal leaving the map, so a map with two exits has two numbers -- and
    the first value of the second is how many monsters the map holds at once.
    The rest of the second list is not declared.

    The third list is where the map's node sits on the world map: `x`, `y`,
    then whether the node waits for the map to be unlocked. The world map
    draws a node only where `y` is below 800, so `9999`, and the `900` of
    `GrasslandsH`, are the game's mark for a map it does not show, published
    as `None`, not as a coordinate. The wiki's own area positions are these
    moved by hand, roughly (-60, -15); they are correlated, not equal.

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
    #: Whether the world map draws the node only once the map is unlocked. A
    #: locked map with this unset still shows its node, greyed.
    world_map_unlock_only: Flag = False

    class Meta:
        match_on = "id"
        hide = ("id",)

    def render(self) -> str:
        needs = ", ".join(str(value) for value in self.portal_requirements)
        return f"map {self.id}: portals {needs}"
