"""One skill."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class Skill(Model):
    """A skill and the statistics its panel shows.

    The game's own list. `ExpType` carries the same names hand-written and stops
    at ten; this is where they actually come from, and it runs to twenty.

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
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
