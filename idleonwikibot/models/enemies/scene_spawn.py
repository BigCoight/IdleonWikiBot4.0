"""One monster a map's own scene script spawns."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.general.maps.map_name import MapName


class SceneSpawn(Model):
    """A monster, the scene whose script spawns it, and that scene's map and world."""

    enemy: str
    scene: int
    world: str
    map: MapName

    def render(self) -> str:
        return f"{self.enemy} @ {self.map.name}"
