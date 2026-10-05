"""Each dungeon's monsters and kill drops, from the kill function."""

from __future__ import annotations

from idleonwikibot.models.dungeons.dungeon_kill import DungeonKill
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The record the facts pass writes the dungeons under.
FACT = "dungeon_kills"


class DungeonKillRepo(Repository[DungeonKill]):
    """`_customblocks.dungeon_kills`, one row per dungeon, keyed by its number.

    A dungeon is what its branch of `_customBlock_dungeonKill` tests and drops;
    a drop the function makes in every dungeon belongs to none of them here.
    """

    sections = (FACTS,)
    category = "Dungeon"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for entry in found["dungeons"]:
            try:
                row = DungeonKill.model_validate(entry)
            except ValueError as error:
                self.version.problem(f"{FACT} {entry.get('dungeon')}: {error}")
                continue
            self.add(str(row.dungeon), row)
