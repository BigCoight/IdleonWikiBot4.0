"""Guild emblems."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class GuildIcon(Model):
    """One guild emblem, in one colourway.

    The section groups emblems by shape -- ``Time_Candy`` in Blue, Red, Green and
    so on -- and gives each group the range of icon numbers it occupies. Flattened
    here so that one row is one picture, which is what the artwork numbering is.
    """

    #: The emblem's shape.
    shape: DisplayText
    #: Which colourway of that shape, e.g. ``Blue``.
    colour: DisplayText
    #: The icon number, which is what the file is named after.
    index: Count

    class Meta:
        match_on = "name"
        hide = ("index",)

    @property
    def name(self) -> str:
        return f"{self.shape} ({self.colour})" if self.colour else self.shape

    def render(self) -> str:
        return self.name
