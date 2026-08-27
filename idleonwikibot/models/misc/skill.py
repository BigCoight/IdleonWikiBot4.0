"""One skill."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class Skill(Model):
    """A skill and the statistics its panel shows.

    The game's own list, which nothing read until now. `ExpType` carried these
    names copied out of 3.0 by hand and stopped at ten; this is where they
    actually come from, and it runs to twenty.

    The two tables are joined by position and the description row is ragged --
    a skill shows between one and twelve statistics -- so the labels are kept as
    a list rather than being forced into columns.
    """

    index: Count
    name: DisplayText
    #: The statistic labels the skill's panel shows, in order. The game's blank
    #: `_` is left out.
    statistics: list[DisplayText] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
