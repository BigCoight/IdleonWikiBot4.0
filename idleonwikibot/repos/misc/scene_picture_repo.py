"""The pictures each map's own code gives its actors, joined to the maps by scene."""

from __future__ import annotations

from idleonwikibot.models.misc.scene_monster import ScenePicture
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.misc.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.misc.map_repo import MapRepo

FACT = "scene_pictures"


class ScenePictureRepo(Repository[ScenePicture]):
    """``_customblocks.scene_pictures`` as rows keyed ``map:picture``, joined as `SceneMonsterRepo` joins."""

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
        for scene, pictures in found["scenes"].items():
            index = map_ids.get(scene_names.get(int(scene), ""))
            if index is None:
                continue
            for picture in pictures:
                self.add(f"{index}:{picture}", ScenePicture(map=index, picture=picture))
