"""One entry of a Caverns list the camp's screens number: a villager, a layered cavern."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class CampEntry(Model):
    """An entry by its place in its list, from 0, and the game's words for it."""

    index: Count
    text: DisplayText

    class Meta:
        match_on = "index"
        #: The entry's place in its list: the key, not a value a player reads.
        hide = ("index",)

    def render(self) -> str:
        return f"{self.index}: {self.text}"
