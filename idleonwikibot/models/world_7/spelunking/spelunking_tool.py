"""One of Spelunking's tools."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class SpelunkingTool(Model):
    """A tool: how far it reaches, what a swing carries and what it costs.

    Entries 10 to 13 of the ragged ``Spelunky`` list, each read at the selected
    tool.
    """

    #: The tool's position, from 0; `Spelunk("BestToolUnlocked")` counts in it.
    index: Count
    name: DisplayText
    #: A rock within this distance of the swing is hit.
    reach: Numeric
    #: The number a swing hands to what it hits, and the `#` of the shop's
    #: best-tool line. What the rock does with it is not settled by the code,
    #: so the name is a proposal and the column is asked about.
    strength: Numeric
    #: Stamina a swing costs, before `Spelunk("StaminaCostMulti")`; a character
    #: with less cannot use the tool.
    stamina_cost: Numeric

    class Meta:
        match_on = "index"
        title = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
