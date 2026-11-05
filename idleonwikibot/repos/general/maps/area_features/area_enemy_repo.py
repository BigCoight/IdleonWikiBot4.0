"""AreaEnemyRepo: the monster a character left in each area fights."""

from __future__ import annotations

from idleonwikibot.models._core.types import shipped
from idleonwikibot.models.general.maps.area_feature import (
    FISHING,
    AreaFeature,
    FeatureKind,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.general.skills.skilling_node_repo import SkillingNodeRepo


class AreaEnemyRepo(Repository[AreaFeature]):
    """Each area's ``enemy`` (`Map.enemy`) by its monster's name, in the maps' order: ``fishing`` where
    the monster is a fishing spot (AFK type ``FISHING``); none where it is a skilling node worked in
    the area (a mining map's ore) or no monster."""

    place = Place("Maps", plumbing=True)

    maps: MapRepo
    monsters: MonsterRepo
    nodes: SkillingNodeRepo

    def build(self) -> None:
        for one in self.maps.as_list:
            worked = {node.id for node in self.nodes.as_list if node.works_in(one.area)}
            monster = self.monsters.get(one.enemy) if one.area and one.enemy not in worked else None
            if monster is not None:
                kind: FeatureKind = "fishing" if monster.afk_type == FISHING else "enemy"
                row = AreaFeature.on(one, kind, shipped(monster.name), id=monster.internal_name)
                self.add(row.key, row)
