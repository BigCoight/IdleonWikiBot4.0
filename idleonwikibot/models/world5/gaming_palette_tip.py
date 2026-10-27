"""One message of the gaming palette screen."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class GamingPaletteTip(Model):
    """A message the palette screen cycles through.

    `Spelunky[15]`, in the order the screen shows them. The game splits each on
    ``|`` into the lines it draws.
    """

    #: Position in the list, which is the order the screen shows them in.
    index: Count
    text: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.text)
