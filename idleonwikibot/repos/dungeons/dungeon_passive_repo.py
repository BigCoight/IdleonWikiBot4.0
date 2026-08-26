"""The dungeon and Flurbo passive bonuses."""

from __future__ import annotations

from idleonwikibot.models.dungeons.dungeon_passive import (
    DungeonPassive,
    DungeonPassiveSet,
)
from idleonwikibot.repos.base import Repository

#: The two sections, and what each one's passives are offered by. The order is
#: the order `sections` declares, and the names are the game's two sources.
SOURCES = ("Dungeon", "Flurbo")


class DungeonPassiveRepo(Repository[DungeonPassiveSet]):
    """`DungPassiveStats` and `DungPassiveStats2`, keyed by source.

    Two sections of the same shape read side by side. Which source a passive
    comes from is the section it is in and nothing else, so it is the key rather
    than a column repeated on every row.

    Named `Dungeon` in full, as `DungeonItemRepo`, `DungeonEnemyRepo`,
    `DungeonEnhancementRepo` and `DungeonTraitRepo` were, for 3.0's
    `DungPassivesRepo`. Singular, because an entry is one source's set.
    """

    sections = ("DungPassiveStats", "DungPassiveStats2")
    category = "Dungeon"

    def build(self) -> None:
        if len(SOURCES) != len(self.sections):
            self.version.problem(
                f"DungeonPassiveRepo reads {len(self.sections)} section(s) but "
                f"names {len(SOURCES)} source(s)"
            )
            return
        for index, source in enumerate(SOURCES):
            passives = []
            for position, row in enumerate(self.section(self.sections[index])):
                try:
                    # `@` is the game's line break inside a name -- `Max@HP` is
                    # one bonus shown on two lines, not two words joined by a
                    # symbol. Done here rather than in `DisplayText`, which every
                    # model shares and where `@` is a real character in several.
                    passives.append(
                        DungeonPassive.from_row([str(row[0]).replace("@", " "), *row[1:]])
                    )
                except ValueError as error:
                    self.version.problem(
                        f"{self.sections[index]} row {position}: {error}"
                    )
            self.add(source, DungeonPassiveSet(source=source, passives=passives))
