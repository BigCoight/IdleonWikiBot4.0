"""Dungeon enhancement rolls."""

from __future__ import annotations

from idleonwikibot.models.dungeons.dungeon_enhancement import DungeonEnhancement
from idleonwikibot.repos.base import Repository


class DungeonEnhancementRepo(Repository[DungeonEnhancement]):
    """Enhancements, flattened out of the section's tiers.

    The same effect appears in more than one tier with different ranges, so the
    tier is kept on the row and the key carries it too.
    """

    sections = ("DungEnhanceINFO",)
    category = "Dungeon"

    def build(self) -> None:
        for tier, group in enumerate(self.section()):
            for index, row in enumerate(group):
                try:
                    entry = DungeonEnhancement.from_row(row)
                except (ValueError, IndexError) as error:
                    self.version.problem(f"DungEnhanceINFO[{tier}][{index}]: {error}")
                    continue
                entry.tier = tier
                self.add(f"{tier}:{entry.effect}", entry)
