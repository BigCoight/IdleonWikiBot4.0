"""The Bravery monument's story: its foes and their lines, and the lines said when a run ends."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import GameTexts
from idleonwikibot.models.world_5.the_caverns.monuments.bravery_enemy import (
    BraveryEnemy,
    BraveryFoeLine,
    BraveryScript,
)
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_overflow_name_facts import (
    BraveryOverflowNameFacts,
)

#: The lines said when a run is lost, and when it is fled.
DEFEAT, FLED = section_indexes("HolesInfo", "BraveryDefeatLines", "BraveryFledLines")


class BraveryEnemyRepo(Repository[BraveryEnemy]):
    """``HolesInfo``'s ``BraveryEnemyLines`` with ``Bravery_EnemyName`` beside them, keyed by the wave."""

    enemies = Across(BraveryEnemy, "HolesInfo", position="wave", line="BraveryEnemyLines", name="Bravery_EnemyName")
    place = Place("The Caverns", "Monuments")


class BraveryScriptRepo(Repository[BraveryScript]):
    """The story in one row, ``bravery``: a foe past the game's names named by `BraveryOverflowNameFacts`."""

    endings = Section(GameTexts, "HolesInfo", entries=(DEFEAT, FLED))
    place = Place("The Caverns", "Monuments", plumbing=True)

    foes: BraveryEnemyRepo
    overflow: BraveryOverflowNameFacts

    def build(self) -> None:
        endings = self.endings
        if endings is None:
            self.version.problem("HolesInfo stops short of the Bravery endings")
            return
        defeat, fled = endings
        foes = self.foes.as_list
        named = sum(1 for one in foes if one.name is not None)
        rule = self.overflow.get("overflow")
        self.add("bravery", BraveryScript(foes=[BraveryFoeLine(foe=one.foe(rule, named), line=one.line) for one in foes],
                                          defeat=defeat.values, fled=fled.values))
