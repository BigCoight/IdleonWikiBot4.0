"""Which monsters a map's own code spawns, beyond the ones its file places.

Two places spawn a monster by its id:

- **A map's own behaviour**, ``scripts.SceneEvents_<scene id>``: its handlers set
  ``dummyMonsterTYPE = "babayaga"`` and create the actor, or call
  ``CreateMonster("mini6a", node, x)``. A call is placed in a scene by which
  scene's prototype it sits inside (:func:`extract.scene_code._scene_bodies`),
  not by which is nearest -- every scene behaviour shares the same handlers'
  shape.
- **An item's drop handler**, outside any scene: a quest item dropped on one map
  calls up a monster, ``52 == CurrentMap && ... && (... CreateMonster("babaHour", 0, 225))``.

The record: ``{"scenes": {"<scene id>": [ids]}, "drops": {"<map index>": [ids]}}``,
each list in the order the code first names the monster. It holds everything
the code spawns -- nodes, critters, boss parts, tutorial monsters too; which of
them a table shows is the reader's choice.

Each scene's body is walked on the syntax tree. A drop is the first call
after a ``N == CurrentMap &&`` test, within :data:`REACH` bytes and before the
code reads ``CurrentMap`` again.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.scenes import MapDrops, SceneWords
from idleonwikibot.models._core.base import Model


def _record(parts: dict[str, Any]) -> Record:
    """The scenes' spawns, and each map's drops."""
    return {"scenes": parts["scenes"]["scenes"], "drops": parts["drops"]["drops"]}


class ScenePicturesRecord(Model):
    """The ``scene_pictures`` record."""

    scenes: dict[str, list[str]]


SCENE_PICTURES = Fact(
    name="scene_pictures",
    at=WHOLE_FILE,
    about="every picture each map's own code gives an actor it placed or makes",
    read=SceneWords((("call", "setAnimation"), ("assign", "DummyText3"))),
    gives=ScenePicturesRecord,
)


class SceneMonstersRecord(Model):
    """The ``scene_monsters`` record."""

    scenes: dict[str, list[str]]
    drops: dict[str, list[str]]


SCENE_MONSTERS = Fact(
    name="scene_monsters",
    at=WHOLE_FILE,
    about="which monsters each map's own code spawns, and which a quest item's drop calls up on a map",
    read=Join(
        {
            "scenes": SceneWords((("assign", "dummyMonsterTYPE"), ("call", "_customBlock_CreateMonster"))),
            # A quest item's drop calls a monster up where a map test guards it.
            # A quest item's drop calls a monster up on a map.
            "drops": MapDrops(reach=1500),
        },
        record=_record,
    ),
    gives=SceneMonstersRecord,
)
