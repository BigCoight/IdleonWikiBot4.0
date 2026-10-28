"""The monsters each map's own code spawns, joined to the maps by scene."""

from __future__ import annotations

from idleonwikibot.facts.general.maps.scene_monsters import SCENE_MONSTERS
from idleonwikibot.models.general.maps.scene_monster import SceneMonster
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo


class SceneMonsterRepo(Repository[SceneMonster]):
    """``_customblocks.scene_monsters`` as rows keyed ``map:monster``.

    A scene's behaviour is numbered by the scene (`MapLayoutRepo`'s id), whose
    name is the map's internal name (`MapRepo`); a drop handler names the map
    index itself. A scene with no map of its own (the tutorial, the player
    select) adds nothing.
    """
    place = Place("Maps", plumbing=True)

    layouts: MapLayoutRepo
    maps: MapRepo

    def build(self) -> None:
        found = self.fact(SCENE_MONSTERS)
        if found is None:
            return
        scene_names = {int(one.id): one.name for one in self.layouts.as_list}
        map_ids = {one.internal_name: int(one.id) for one in self.maps.as_list}
        for scene, ids in found.scenes.items():
            index = map_ids.get(scene_names.get(int(scene), ""))
            if index is None:
                continue
            for monster in ids:
                self.add(f"{index}:{monster}", SceneMonster(map=index, monster=monster, how="scene"))
        for dropped_on, ids in found.drops.items():
            for monster in ids:
                key = f"{dropped_on}:{monster}"
                if key not in self.by_key:
                    self.add(key, SceneMonster(map=int(dropped_on), monster=monster, how="drop"))
