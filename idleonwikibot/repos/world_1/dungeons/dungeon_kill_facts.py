"""Each dungeon's monsters and kill drops, from the kill function."""

from __future__ import annotations

from idleonwikibot.facts.world_1.dungeons.dungeon_kills import DUNGEON_KILLS
from idleonwikibot.models.world_1.dungeons.dungeon_kill import DungeonKill
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class DungeonKillFacts(Repository[DungeonKill]):
    """`_customblocks.dungeon_kills`, one row per dungeon, keyed by its number.

    A dungeon is what its branch of `_customBlock_dungeonKill` tests and drops;
    a drop the function makes in every dungeon belongs to none of them here.
    """
    place = Place("Dungeons")

    def build(self) -> None:
        found = self.fact(DUNGEON_KILLS)
        if found is None:
            return
        for entry in found.dungeons:
            try:
                row = DungeonKill.model_validate(entry)
            except ValueError as error:
                self.version.problem(f"{DUNGEON_KILLS.name} {entry.dungeon}: {error}")
                continue
            self.add(str(row.dungeon), row)
