"""One of Bubba's megaflesh."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class BubbaMegaflesh(Model):
    """One of Bubba's megaflesh.

    Read from entries 42, 38 of the ragged ``Spelunky`` list, in step.
    """

    #: The position within each entry, from 0.
    index: Count
    #: The megaflesh's name.
    name: DisplayText
    #: What owning it does.
    description: DisplayText

    class Meta:
        match_on = "index"
        title = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
