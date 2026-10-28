"""The pictures each map's own code gives its actors, joined to the maps by scene."""

from __future__ import annotations

from idleonwikibot.facts.general.maps.scene_monsters import SCENE_PICTURES
from idleonwikibot.models.general.maps.scene_monster import ScenePicture
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo


class ScenePictureRepo(Repository[ScenePicture]):
    """``_customblocks.scene_pictures`` as rows keyed ``map:picture``, joined as `SceneMonsterRepo` joins."""
    place = Place("Maps", plumbing=True)

    layouts: MapLayoutRepo
    maps: MapRepo

    def build(self) -> None:
        found = self.fact(SCENE_PICTURES)
        if found is None:
            return
        scene_names = {int(one.id): one.name for one in self.layouts.as_list}
        map_ids = {one.internal_name: int(one.id) for one in self.maps.as_list}
        for scene, pictures in found.scenes.items():
            index = map_ids.get(scene_names.get(int(scene), ""))
            if index is None:
                continue
            for picture in pictures:
                self.add(f"{index}:{picture}", ScenePicture(map=index, picture=picture))
