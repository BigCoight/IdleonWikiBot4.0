"""The Death Note's monsters, world by world."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.enemies.deathnote.death_note_mob import DeathNoteMob
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place

#: The first world the section covers. Its list 0 is world 1, so the position in
#: the section is one less than the world it belongs to.
FIRST_WORLD = section_column(1)


class DeathNoteMonsterRepo(Repository[DeathNoteMob]):
    """`DeathNoteMobs`, keyed by the monster's registration key.

    The section is one list per world rather than a table of rows, so a row here
    is assembled from a world's list and the position inside it.

    **A monster appears on exactly one world's page**, so the registration key
    is a usable key; a monster reached twice would be reported as a duplicate
    rather than silently overwriting, which is the behaviour wanted if the game
    ever lists one twice.
    """

    sections = ("DeathNoteMobs",)
    place = Place("Deathnote")
    names_from = NameSource.MONSTER

    def build(self) -> None:
        worlds: Any = self.section()
        if not isinstance(worlds, list):
            self.version.problem(
                f"DeathNoteMobs is a {type(worlds).__name__}, not the one list "
                f"per world this repository reads"
            )
            return
        for offset, monsters in enumerate(worlds):
            if not isinstance(monsters, list):
                self.version.problem(
                    f"DeathNoteMobs[{offset}] is a {type(monsters).__name__}, "
                    f"not a list of monsters"
                )
                continue
            for position, monster in enumerate(monsters):
                self.add(
                    str(monster),
                    DeathNoteMob(
                        world=offset + FIRST_WORLD,
                        position=position,
                        monster=str(monster),
                    ),
                )
