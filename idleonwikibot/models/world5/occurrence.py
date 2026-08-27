"""One occurrence -- the secrets scattered across the world map."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class Occurrence(Model):
    """A named thing hidden on a map, and the riddle pointing at it.

    Five of the eight columns are unnamed. Two are plainly a position -- they
    are the only pair in the row big enough to be map coordinates and they move
    together -- but "plainly" is not evidence, so they keep neutral names and
    are asked about with the rest.
    """

    name: DisplayText = at(0)
    x1: Numeric = at(1)
    x2: Numeric = at(2)
    x3: Count = at(3)
    x4: Count = at(4)
    x5: Numeric = at(5)
    x6: Numeric = at(6)
    #: The riddle -- `Found in World 1, where boredom meets bean`.
    description: DisplayText = at(7)

    class Meta:
        width = 8
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
