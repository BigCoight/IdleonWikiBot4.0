"""One constellation of the star chart."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class StarChartConstellation(Model):
    """A constellation: where it is, what unlocks it, what it pays.

    The name is not in the data, so it is derived: the world comes from the map
    index and the number counts within it, and a constellation added to the game
    renumbers itself. **A world letter with a running count corrected by hand**
    -- `1 + n - 12`, `- 23`, `- 34`, `- 44`, `- 54` -- is a table of row
    positions written as arithmetic, and one written that way has a branch that
    can never fire and skips the letter `F`.
    """

    name: str
    #: Which map the constellation sits above. Its world is this divided by the
    #: game's fixed maps-per-world.
    map_index: Count = at(0)
    x1: Numeric = at(1)
    x: Count = at(2)
    y: Count = at(3)
    x2: Numeric = at(4)
    x3: Numeric = at(5)
    star_chart_points: Count = at(6)
    requirement: DisplayText = at(7)
    kind: Count = at(8)

    class Meta:
        width = 9
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {self.requirement}"
