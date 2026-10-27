"""One of World 2's islands."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class IslandExpedition(Model):
    """An island: its name, what it does, and what it costs to unlock.

    ``costs[n]`` is its price with ``n`` islands already unlocked, paid from
    ``OptionsListAccount[162]``.
    """

    index: Count
    #: The screen draws it followed by ``ISLAND``.
    name: DisplayText
    description: DisplayText
    costs: list[Numeric] = []

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.name}: " + ", ".join(f"{one:g}" for one in self.costs)
