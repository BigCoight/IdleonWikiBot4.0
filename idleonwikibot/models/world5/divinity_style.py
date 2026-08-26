"""DivinityStyle."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText


class DivinityStyle(Model):
    """One DivinityStyle row."""

    name: DisplayText = column(0)
    desc: DisplayText = column(1)

    class Meta:
        width = 2
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
