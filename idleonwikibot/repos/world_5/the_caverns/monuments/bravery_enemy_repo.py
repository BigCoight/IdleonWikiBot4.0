"""The Bravery monument's foes."""

from __future__ import annotations

from idleonwikibot.core.text import nth
from idleonwikibot.models.world_5.the_caverns.monuments.bravery_enemy import BraveryEnemy
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

#: The foes' names and their lines, by wave.
NAMES, LINES = section_indexes("HolesInfo", "Bravery_EnemyName", "BraveryEnemyLines")


class BraveryEnemyRepo(Repository[BraveryEnemy]):
    """`HolesInfo[33]` and `[34]` by wave, keyed by the wave.

    A row per position either list reaches. Where the names run out the game
    computes the name, and the row carries none rather than a made-up one.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "Monuments")

    def build(self) -> None:
        found = entries(self, NAMES, LINES)
        if found is None:
            return
        names, lines = found
        for wave in range(max(len(names), len(lines))):
            try:
                enemy = BraveryEnemy(
                    wave=wave, name=nth(names, wave), line=nth(lines, wave)
                )
            except ValueError as error:
                self.version.problem(f"HolesInfo[{NAMES}] wave {wave}: {error}")
                continue
            self.add(str(wave), enemy)
