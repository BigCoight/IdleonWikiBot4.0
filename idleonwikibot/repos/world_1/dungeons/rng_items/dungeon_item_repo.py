"""Dungeon RNG items."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Figures, Texts
from idleonwikibot.models.account.achievements.achievement import Achievement
from idleonwikibot.models.world_1.dungeons.rng_items.dungeon_item import DungeonItem
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection, Value
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.achievements.achievement_repo import AchievementRepo

#: The row stores rarity as an index into this.
RARITIES = ("Common", "Uncommon", "Rare", "Epic", "Legendary")

NAME = section_column(0)
BONUS = section_column(1)
INCREMENT = section_column(2)
RARITY = section_column(3)
DESC = section_column(4)
LEVEL_TEXT = section_column(5)
BASE = section_column(6)
MAX_LEVEL = section_column(7)


class DungeonItemRepo(Repository[DungeonItem]):
    """Dungeon RNG items, with the achievement that unlocks each and its world.

    `UnlockinRNGitems[i]` is the index of the achievement unlocking item `i`;
    the game names it from `RegAchieves` only where the value is above 1, so 0
    and 1 are no achievement rather than the first two. The achievement is
    carried by name, taken from `AchievementRepo` so the two cannot disagree.
    """

    item_rows = KeyedSection(Texts, "DungItems")
    unlocks = Value(Figures, "UnlockinRNGitems")
    columns_from = "DungItems"
    place = Place("Dungeons", "RNG Items")

    achievements: AchievementRepo

    def build(self) -> None:
        unlocks = self.unlocks.values
        for key, entry in self.item_rows.items():
            row = entry.values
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
            unlocker = self._unlocker(key, unlocks)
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
                        "unlock_achievement": None if unlocker is None else unlocker.name,
                        "unlock_world": None if unlocker is None else unlocker.world,
                    }
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"DungItems[{key}]: {error}")
                continue
            self.add(item.name, item)

    def _unlocker(self, key: str, unlocks: list[int | float]) -> Achievement | None:
        """The achievement unlocking item ``key``, if any."""
        try:
            which = int(unlocks[int(key)])
        except (IndexError, ValueError):
            self.version.problem(f"UnlockinRNGitems has no index for DungItems[{key}]")
            return None
        if which <= 1:
            return None
        if which >= len(self.achievements):
            self.version.problem(
                f"UnlockinRNGitems[{key}] names achievement {which}, which "
                f"AchievementRepo has not got"
            )
            return None
        return self.achievements.at(which)
