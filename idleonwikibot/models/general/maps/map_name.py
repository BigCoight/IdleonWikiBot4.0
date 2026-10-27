"""A map's internal name, its display name and its index."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class MapName(Model):
    """One map.

    Three parallel sections, joined by position and nothing else: ``MapName``
    holds the internal name, ``MapDispName`` what a player sees, and the index
    is the position itself -- which is what every other map table is indexed by,
    so it is recorded rather than left implicit.

    161 of the 327 slots are the game's padding, named ``Z`` in both sections.
    They stay in the ordered export because the index is the join, and are kept
    out of the keyed one where 161 rows would collide under one key.
    """

    id: Count
    internal_name: str
    name: DisplayText

    class Meta:
        match_on = "id"
        hide = ("id", "internal_name")

    def render(self) -> str:
        return self.name
