"""A tool the Research grid lets a player place on an observation."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class ResearchMagnifier(Model):
    """A tool the Research grid lets a player place on an observation.

    Read from entries 7, 8 of the ragged ``Research`` list, in step.
    """

    #: The position within each entry, from 0.
    index: Count
    #: The tool's name.
    name: DisplayText
    #: What placing it on an observation does.
    description: DisplayText

    class Meta:
        match_on = "index"
        title = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
