"""A dungeon trait set: what it is called, what unlocks it, what is in it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class DungeonTraitSet(Model):
    """One set of dungeon traits.

    A trait has no property in the game's data beyond its text, so it is a
    string: wrapping each in a model holding a single `name` field puts a
    `[{"name": "+5 Max HP"}]` tree in the export to carry a list of strings. If
    one ever gains a second field this becomes a model again.
    """

    name: str
    #: The dungeon rank that unlocks the set.
    rank: Count
    traits: list[DisplayText] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} (rank {self.rank}): {len(self.traits)} traits"
