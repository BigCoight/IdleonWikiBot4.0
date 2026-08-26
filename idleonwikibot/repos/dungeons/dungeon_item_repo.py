"""Dungeon RNG items."""

from __future__ import annotations

from idleonwikibot.models.dungeons.dungeon_item import DungeonItem
from idleonwikibot.repos.base import Repository

#: The row stores rarity as an index into this.
RARITIES = ("Common", "Uncommon", "Rare", "Epic", "Legendary")

NAME, BONUS, INCREMENT, RARITY, DESC, LEVEL_TEXT, BASE, MAX_LEVEL = range(8)


class DungeonItemRepo(Repository[DungeonItem]):
    """Dungeon RNG items.

    3.0 also read ``UnlockRNG`` to work out which achievement unlocks each item
    and hence which world it belongs to. That section is not in this version, so
    neither field is invented here.
    """

    sections = ("DungItems",)
    category = "Dungeon"

    def build(self) -> None:
        for key, row in self.section().items():
            try:
                rarity = int(row[RARITY])
            except (ValueError, IndexError) as error:
                self.version.problem(f"DungItems[{key}]: {error}")
                continue
            if not 0 <= rarity < len(RARITIES):
                self.version.problem(
                    f"DungItems[{key}]: rarity {rarity} is outside the "
                    f"{len(RARITIES)} known rarities."
                )
                continue
            try:
                item = DungeonItem.model_validate(
                    {
                        "name": row[NAME],
                        "bonus": row[BONUS],
                        "increment": row[INCREMENT],
                        "rarity": RARITIES[rarity],
                        "description": row[DESC],
                        "level_text": row[LEVEL_TEXT],
                        "base_value": row[BASE],
                        "max_level": row[MAX_LEVEL],
                    }
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"DungItems[{key}]: {error}")
                continue
            self.add(item.name, item)
