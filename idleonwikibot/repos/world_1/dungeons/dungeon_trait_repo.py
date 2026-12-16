"""The dungeon trait sets."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_1.dungeons.dungeon_trait import DungeonTraitSet
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class DungeonTraitRepo(Repository[DungeonTraitSet]):
    """`TraitDescriptions`, cut into the nine sets the game shows.

    The section is 28 descriptions in one flat list; the sets, their names and
    their rank requirements are in `overrides/tables/dungeon_traits.toml`. The cut is
    made from consecutive counts rather than from written-down slice boundaries,
    so a set that grows by one only needs its own number changed instead of every
    later pair.

    Named `Dungeon` in full, as `DungeonItemRepo`, `DungeonEnemyRepo` and
    `DungeonEnhancementRepo` are.
    """

    descriptions = Section(Texts, "TraitDescriptions", one=True)
    place = Place("Dungeons")

    def build(self) -> None:
        descriptions = self.descriptions.values
        sets = load("dungeon_traits").get("set", [])

        wanted = sum(int(one["traits"]) for one in sets)
        if wanted != len(descriptions):
            # Loud rather than quiet: a mismatch means the cut is wrong for every
            # set after the point the game changed, and publishing nine sets whose
            # contents have all shifted by one is the silent failure this guards.
            self.version.problem(
                f"TraitDescriptions holds {len(descriptions)} trait(s) but "
                f"overrides/tables/dungeon_traits.toml accounts for {wanted}. The sets "
                f"are cut in order, so every set after the change is wrong."
            )
            return

        start = 0
        for one in sets:
            count = int(one["traits"])
            self.add(
                str(one["name"]),
                DungeonTraitSet(
                    name=str(one["name"]),
                    rank=one["rank"],
                    traits=descriptions[start : start + count],
                ),
            )
            start += count
