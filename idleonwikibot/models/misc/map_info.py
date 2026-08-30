"""What a map's portals need, and how crowded it gets."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count


class MapInfo(Model):
    """One entry of ``MapDetails``.

    Three lists per row. The first is the portal requirements -- one kill count
    per portal leaving the map, so a map with two exits has two numbers -- and
    the first value of the second is how many monsters the map holds at once.
    The rest of the second list and all of the third are screen coordinates,
    which nothing on the wiki reads and which are left undeclared rather than
    exported under invented names.

    The section arrives as the real nested structure, so a single-portal row and
    a multi-portal one read the same way. A parser that flattens them differently
    needs a comment explaining the inconsistency.
    """

    id: Count
    portal_requirements: list[Count]
    max_on_screen: Count

    class Meta:
        match_on = "id"

    def render(self) -> str:
        needs = ", ".join(str(value) for value in self.portal_requirements)
        return f"map {self.id}: portals {needs}"
