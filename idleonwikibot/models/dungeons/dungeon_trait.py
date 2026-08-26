"""A dungeon trait set: what it is called, what unlocks it, what is in it."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class DungeonTraitSet(Model):
    """One set of dungeon traits.

    3.0 wrapped each trait in a `DungTrait` model holding a single `name` field,
    which put a `[{"name": "+5 Max HP"}]` tree in the export to carry a list of
    strings. A trait has no other property in the game's data, so it is a string
    here; if one ever gains a second field this becomes a model again.
    """

    name: str
    #: The dungeon rank that unlocks the set.
    rank: Count
    traits: list[DisplayText] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} (rank {self.rank}): {len(self.traits)} traits"
