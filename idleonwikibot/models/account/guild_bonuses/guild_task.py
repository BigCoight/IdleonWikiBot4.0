"""One guild task."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText


class GuildTask(Model):
    """A task the guild sets, how much of it, and the points it pays."""

    name: DisplayText = at(0)
    quantity: Count = at(1)
    guild_points: Count = at(2)

    class Meta:
        width = 3
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} x{self.quantity} ({self.guild_points} GP)"
