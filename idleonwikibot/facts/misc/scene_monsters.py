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
"""

from __future__ import annotations

import re
from typing import cast

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.scene_code import _scene_bodies
from idleonwikibot.facts.misc.scene_portals import _Tree
from idleonwikibot.models.base import Model

#: A monster set to be made, or made, by its id.
SPAWN = re.compile(rb'(?:dummyMonsterTYPE="|_customBlock_CreateMonster\(")(\w+)"')
#: A drop handler's map test, then the first monster it makes before any other map test.
DROPPED = re.compile(rb'(\d+)==a\.engine\.getGameAttribute\("CurrentMap"\)&&(?:(?!CurrentMap).){0,1500}?_customBlock_CreateMonster\("(\w+)"', re.S)


def _ordered(ids: list[str]) -> list[str]:
    return list(dict.fromkeys(ids))


def read_scene_monsters(root: Node, source: bytes) -> Record:
    """``{"scenes": {scene: [ids]}, "drops": {map: [ids]}}``.

    Raises:
        FactNotFound: If no scene behaviour spawns a monster.
    """
    bodies = _scene_bodies(cast(Tree, _Tree(root)))
    scenes: dict[str, list[str]] = {}
    for scene, start, end in bodies:
        found = _ordered([match.group(1).decode() for match in SPAWN.finditer(source, start, end)])
        if found:
            scenes[str(scene)] = found
    if not scenes:
        raise FactNotFound("no scene behaviour spawns a monster in the known shape")
    inside = sorted((start, end) for _scene, start, end in bodies)
    drops: dict[str, list[str]] = {}
    for match in DROPPED.finditer(source):
        if any(start <= match.start() < end for start, end in inside):
            continue
        drops.setdefault(match.group(1).decode(), []).append(match.group(2).decode())
    return {"scenes": scenes, "drops": {key: _ordered(ids) for key, ids in drops.items()}}


#: A picture a scene gives an actor it placed (``setAnimation``) or one it is about to make (``DummyText3``).
PICTURE = re.compile(rb'(?:setAnimation\("|DummyText3=")(\w+)"')


def read_scene_pictures(root: Node, source: bytes) -> Record:
    """``{"scenes": {scene: [pictures]}}``: every picture a map's own behaviour names.

    A placed actor's picture is set with ``getActor(n).setAnimation("Woodsman")``;
    an actor the scene makes takes the picture written to ``DummyText3`` before
    ``createRecycledActor`` (``Doggy``, ``Raft``). The same variable carries a
    popup's text elsewhere (``KillDialogueEarly``), so a reader keeps only the
    pictures it can name.

    Raises:
        FactNotFound: If no scene behaviour names a picture.
    """
    scenes: dict[str, list[str]] = {}
    for scene, start, end in _scene_bodies(cast(Tree, _Tree(root))):
        found = _ordered([match.group(1).decode() for match in PICTURE.finditer(source, start, end)])
        if found:
            scenes[str(scene)] = found
    if not scenes:
        raise FactNotFound("no scene behaviour names a picture in the known shape")
    return {"scenes": scenes}


class ScenePicturesRecord(Model):
    """The ``scene_pictures`` record."""

    scenes: dict[str, list[str]]


SCENE_PICTURES = Fact(
    name="scene_pictures",
    at=WHOLE_FILE,
    about="every picture each map's own code gives an actor it placed or makes",
    read=read_scene_pictures,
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
    read=read_scene_monsters,
    gives=SceneMonstersRecord,
)
