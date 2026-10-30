"""The dungeon and Flurbo passive bonuses."""

from __future__ import annotations

from idleonwikibot.facts.world_1.dungeons.passive_stats.dungeon_passive_caps import (
    DUNGEON_PASSIVE_CAPS,
)
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_1.dungeons.passive_stats.dungeon_passive import (
    DungeonPassive,
    DungeonPassiveSet,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

#: The two sections, and what each one's passives are offered by. The order is
#: the order `sections` declares, and the names are the game's two sources.
SOURCES = ("Dungeon", "Flurbo")

#: Each source's section, in the order of `SOURCES`.
PASSIVE_SECTIONS = ("DungPassiveStats", "DungPassiveStats2")


class DungeonPassiveRepo(Repository[DungeonPassiveSet]):
    """`DungPassiveStats` and `DungPassiveStats2`, keyed by source.

    Two sections of the same shape read side by side. Which source a passive
    comes from is the section it is in and nothing else, so it is the key rather
    than a column repeated on every row.

    Named `Dungeon` in full, as `DungeonItemRepo`, `DungeonEnemyRepo`,
    `DungeonEnhancementRepo` and `DungeonTraitRepo` are. Singular, because an
    entry is one source's set.

    Each set's ``max_level`` is the ``dungeon_passive_caps`` code fact's: the
    game buys a passive level only under it.
    """

    first = Section(Texts, PASSIVE_SECTIONS[0])
    second = Section(Texts, PASSIVE_SECTIONS[1])
    place = Place("Dungeons", "Passive Stats")

    def build(self) -> None:
        if len(SOURCES) != len(PASSIVE_SECTIONS):
            self.version.problem(
                f"DungeonPassiveRepo reads {len(PASSIVE_SECTIONS)} section(s) but "
                f"names {len(SOURCES)} source(s)"
            )
            return
        found = self.fact(DUNGEON_PASSIVE_CAPS)
        caps = found.root if found is not None else {}
        for index, source in enumerate(SOURCES):
            passives = []
            for position, entry in (self.first, self.second)[index].items():
                row = entry.values
                try:
                    # `@` is the game's line break inside a name -- `Max@HP` is
                    # one bonus shown on two lines, not two words joined by a
                    # symbol. Done here rather than in `DisplayText`, which every
                    # model shares and where `@` is a real character in several.
                    passive = DungeonPassive.from_row([row[0].replace("@", " "), *row[1:]], position=position)
                    passives.append(passive)
                except ValueError as error:
                    self.version.problem(
                        f"{PASSIVE_SECTIONS[index]} row {position}: {error}"
                    )
            self.add(source, DungeonPassiveSet(source=source, passives=passives, max_level=caps.get(source)))
