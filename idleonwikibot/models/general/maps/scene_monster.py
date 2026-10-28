"""A monster a map's own code spawns."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class SceneMonster(Model):
    """One monster id one map's code spawns, and where the code says so.

    ``how`` is ``scene`` for the map's own behaviour and ``drop`` for a quest
    item's drop handler that tests the map (`facts.general.maps.scene_monsters`).
    """

    map: Count
    monster: str
    how: str

    def render(self) -> str:
        return f"map {self.map}: {self.monster} ({self.how})"


class ScenePicture(Model):
    """One picture one map's code gives an actor (`facts.general.maps.scene_monsters.SCENE_PICTURES`)."""

    map: Count
    picture: str

    def render(self) -> str:
        return f"map {self.map}: {self.picture}"
