"""Bribe."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.term_row import WordsInDesc
from idleonwikibot.models._core.types import Count, DisplayText


class Bribe(Model, WordsInDesc):
    """One row of the game's BribeDescriptions data."""

    name: DisplayText = column(0)
    desc: DisplayText = column(1)
    cost: Count = column(2)
    type: DisplayText = column(3)
    int_name: DisplayText = column(4)
    amount: DisplayText = column(5)

    class Meta:
        width = 6
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
