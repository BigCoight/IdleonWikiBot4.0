"""One dungeon's monsters and what its kills drop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class DungeonKill(Model):
    """One dungeon, as the kill function's branch for it reads.

    Read from the ``dungeon_kills`` code fact (`facts.world_1.dungeons.dungeon_kills`).
    """

    #: The game's number for the dungeon: what `Dungon()` answers, 1 to 3.
    dungeon: Count
    #: The monster types the dungeon's branch tests.
    monsters: list[str]
    #: The items the dungeon's branch drops by name.
    items: list[str]

    def render(self) -> str:
        return f"dungeon {self.dungeon}: {len(self.monsters)} monsters, {len(self.items)} items"
