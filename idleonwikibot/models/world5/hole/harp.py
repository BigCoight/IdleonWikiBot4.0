"""The Hole's harp."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class HarpNote(Model):
    """One harp note.

    The game ships the harp's mechanics and never a note's name, so the name
    comes from `overrides/tables/hole_tables.toml` and the note *is* its position.
    """

    index: Count
    name: str

    class Meta:
        match_on = "index"
        # Keyed by the note's number, and the game gives it a name.
        title = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
