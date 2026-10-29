"""Which monster each map's own scene script spawns."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import whole
from idleonwikibot.facts.enemies.scene_spawns import SCENE_SPAWNS
from idleonwikibot.models.enemies.scene_spawn import SceneSpawn
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import maps_per_world, worlds
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo

#: Stencyl's scene table, scene number to the scene's name, which is its map's internal name.
SCENES_SECTION = "_scenes"


class SceneSpawnFacts(Repository[SceneSpawn]):
    """One row per monster and the scene that spawns it, keyed ``enemy:scene``.

    A scene's name is its map's internal name (``GrasslandsH`` is map 43, The
    Royal Castle), so the map and its world follow. A scene with no map of that
    name (a title screen, a cutscene) is left out.
    """

    place = Place("Enemies")

    maps: MapNameRepo

    def build(self) -> None:
        fact = self.fact(SCENE_SPAWNS)
        if fact is None or not self.version.has_section(SCENES_SECTION):
            return
        scenes = {whole(row["id"], f"{SCENES_SECTION} id"): str(row.get("name") or "") for row in self.version.section_records(SCENES_SECTION)
                  if row.get("id") is not None}
        names, per_world = worlds(), maps_per_world()
        for number, enemies in fact.scenes.items():
            found = self.maps.get(scenes.get(int(number), ""))
            if found is None or int(found.id) // per_world >= len(names):
                continue
            for enemy in enemies:
                self.add(f"{enemy}:{number}", SceneSpawn(
                    enemy=enemy, scene=int(number), world=names[int(found.id) // per_world], map=found))
