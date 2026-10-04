"""The monsters each map's own code spawns, joined to the maps by scene."""

from __future__ import annotations

from idleonwikibot.models.misc.scene_monster import SceneMonster
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.misc.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.misc.map_repo import MapRepo

FACT = "scene_monsters"


class SceneMonsterRepo(Repository[SceneMonster]):
    """``_customblocks.scene_monsters`` as rows keyed ``map:monster``.

    A scene's behaviour is numbered by the scene (`MapLayoutRepo`'s id), whose
    name is the map's internal name (`MapRepo`); a drop handler names the map
    index itself. A scene with no map of its own (the tutorial, the player
    select) adds nothing.
    """

    sections = (FACTS,)
    category = "Misc"

    layouts: MapLayoutRepo
    maps: MapRepo

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        scene_names = {int(one.id): one.name for one in self.layouts.as_list}
        map_ids = {one.internal_name: int(one.id) for one in self.maps.as_list}
        for scene, ids in found["scenes"].items():
            index = map_ids.get(scene_names.get(int(scene), ""))
            if index is None:
                continue
            for monster in ids:
                self.add(f"{index}:{monster}", SceneMonster(map=index, monster=monster, how="scene"))
        for index, ids in found["drops"].items():
            for monster in ids:
                key = f"{index}:{monster}"
                if key not in self.by_key:
                    self.add(key, SceneMonster(map=int(index), monster=monster, how="drop"))
