"""One constellation of the star chart."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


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
    #: Where the star is drawn, across: the game places it at (`x` - 8, `y` - 40).
    x: Numeric = at(1)
    #: Where the star is drawn, down.
    y: Count = at(2)
    #: The smallest progress that completes it; for kind 0 progress must also be at
    #: most `requirement_max`.
    requirement_min: Count = at(3)
    #: The largest progress that completes a kind-0 constellation.
    requirement_max: Numeric = at(4)
    #: Characters that must complete it before it counts: the chart says *Not done by
    #: this player yet* until this many have.
    players_required: Numeric = at(5)
    star_chart_points: Count = at(6)
    requirement: DisplayText = at(7)
    kind: Count = at(8)

    class Meta:
        width = 9
        match_on = "name"
        hide = ("map_index",)

    def render(self) -> str:
        return f"{self.name}: {self.requirement}"
