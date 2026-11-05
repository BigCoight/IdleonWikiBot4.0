"""AreaBossRepo: the world boss fought in each area."""

from __future__ import annotations

from idleonwikibot.models._core.types import shipped
from idleonwikibot.models.enemies.bosses.boss_rules import BossFight
from idleonwikibot.models.general.maps.area_feature import AreaFeature
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.bosses.boss_rules_facts import BossRulesFacts
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo


class AreaBossRepo(Repository[AreaFeature]):
    """Each boss fight's boss in the area of the fight's map (`BossRulesFacts`), by its monster's name.

    ``BossDetails`` holds a boss once per difficulty, the fights in order, so a fight's first entry
    follows every earlier fight's difficulties; that entry's monster is the boss.
    """

    place = Place("Maps", plumbing=True)

    maps: MapRepo
    bosses: BossRulesFacts
    details: BossDetailRepo
    monsters: MonsterRepo

    def build(self) -> None:
        details, maps = self.details.as_list, self.maps.as_list
        for rules in self.bosses.as_list:
            first = 0
            for fight in sorted(rules.fights, key=BossFight.boss_of):
                at, first = first, first + fight.difficulties
                if fight.map is None or at >= len(details) or not 0 <= fight.map < len(maps) or not maps[fight.map].area:
                    continue
                monster = self.monsters.get(details[at].internal_name)
                if monster is not None:
                    row = AreaFeature.on(maps[fight.map], "boss", shipped(monster.name), id=monster.internal_name)
                    self.add(row.key, row)
