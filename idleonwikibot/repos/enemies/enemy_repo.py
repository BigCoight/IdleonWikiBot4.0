"""Every monster, joined to everything the game says about it."""

from __future__ import annotations

from idleonwikibot.models.enemies.enemy import Enemy
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.enemy_nav_repo import EnemyNavRepo
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.enemies.monster_map_repo import MonsterMapRepo
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo


class EnemyRepo(Repository[Enemy]):
    """One entry per monster, keyed by its registration name.

    An aggregator: five repositories key off the same monster
    name, and joining them here puts the decision about what a monster *is* in
    a place that can fail loudly, rather than leaving it to whoever reads the
    export.

    There is no wiki note: it comes from a repository this project does not
    port. Every part is optional and a missing one is not reported -- only 18
    monsters are bosses,
    145 have a navigation entry of 366, and a monster on no map is something the
    game's own tables disagree about rather than a fault in reading them.
    """

    sections = ()
    place = Place("Enemies")
    names_from = NameSource.MONSTER

    monsters: MonsterRepo
    tables: MonsterDropRepo
    maps: MonsterMapRepo
    navigation: EnemyNavRepo
    bosses: BossDetailRepo

    def build(self) -> None:
        for monster in self.monsters.as_list:
            name = str(monster.internal_name)
            self.add(
                name,
                Enemy(
                    internal_name=name,
                    details=monster,
                    drops=self.tables.get(name),
                    map_data=self.maps.get(name),
                    navigation=self.navigation.get(name),
                    boss=self.bosses.get(name),
                ),
            )
