"""Dungeon enhancement rolls."""

from __future__ import annotations

from idleonwikibot.models.world_1.dungeons.dungeon_enhancement import DungeonEnhancement
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.places import Place


class DungeonEnhancementRepo(Repository[DungeonEnhancement]):
    """Enhancements, flattened out of the section's tiers.

    The same effect appears in more than one tier with different ranges, so the
    tier is kept on the row and the key carries it too.
    """

    tiers = GroupedSection(DungeonEnhancement, "DungEnhanceINFO", group="tier")
    place = Place("Dungeons")

    def build(self) -> None:
        for tier in self.tiers:
            for entry in tier.rows.values():
                self.add(f"{tier.position}:{entry.effect}", entry)
