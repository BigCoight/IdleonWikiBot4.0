"""What the Bravery monument names a foe past the end of its list."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class BraveryOverflowName(Model):
    """The foe of a fight past ``HolesInfo[names_list]``: ``prefix`` then a number from 1.

    `facts.world_5.the_caverns.monuments.bravery_overflow_name`.
    """

    #: The game's own text, underscores and all: a display type would trim its last one.
    prefix: str
    names_list: Count

    class Meta:
        match_on = "prefix"

    def name(self, past: int) -> str:
        """The foe ``past`` places beyond the list's end, 1 for the first."""
        return f"{self.prefix}{past}"

    def render(self) -> str:
        return f"{self.prefix}N"
