"""DivinityStyle."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class DivinityStyle(Model):
    """One DivinityStyle row, with the Divinity level it opens at.

    ``level_required`` is the game's ``Divinity("StyleLvReq", index)``; None
    where the build's code could not be read.
    """

    name: DisplayText = column(0)
    #: The style's text: a line of flavour, then `@`, then what the style gives per hour,
    #: drawn by ActorEvents_577._event_5.
    description: DisplayText = column(1)
    level_required: Count | None = None

    class Meta:
        width = 2
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
