"""One row of the Royal Guardian's resource table."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count


class RoyalResource(Model):
    """Four numbers, none of them named anywhere.

    The whole row is unnamed: the table carries no text at all, so there is
    nothing in it to reason from and no logic rule reads it. It is carried
    because eighty rows of real data are worth more catalogued than left out,
    and all four columns are on the developer question list.

    Keyed by position, which is the only identity it has.
    """

    index: Count
    x1: Count = at(0)
    x2: Count = at(1)
    x3: Count = at(2)
    x4: Count = at(3)

    class Meta:
        width = 4
        match_on = "index"

    def render(self) -> str:
        return f"{self.index}: {self.x1}, {self.x2}, {self.x3}, {self.x4}"
