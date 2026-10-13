"""The monsters each map's own scene script spawns.

A map whose monster is not its AFK target places it from the scene's own events
(``scripts.SceneEvents_<n>``): the script sets ``dummyMonsterTYPE`` to the
monster's id and creates it, once per spawn point. The Royal Castle's
(``SceneEvents_160``, ``GrasslandsH``) spawns ``fm_rat``, Verminous, fifteen
times. A scene's number is its place in the scene table (``_scenes``).

**A hand reader**: the scene a spawn belongs to is the class the code sits in,
which no shape reads; each ``dummyMonsterTYPE="..."`` belongs to the nearest
``z["scripts.SceneEvents_<n>"]`` registration before it.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

SCENE = re.compile(r'z\["scripts\.SceneEvents_(\d+)"\]=')
SPAWN = re.compile(r'dummyMonsterTYPE="(\w+)"')


def read_scene_spawns(root: Node, source: bytes) -> Record:
    """Each scene's spawned monsters, in the code's order, each once.

    Raises:
        FactNotFound: If no scene registers or none spawns a monster.
    """
    text = source.decode("utf-8", errors="replace")
    scenes = [(found.start(), found.group(1)) for found in SCENE.finditer(text)]
    if not scenes:
        raise FactNotFound("scene spawns: no scripts.SceneEvents_<n> registration")
    out: dict[str, list[str]] = {}
    at = 0
    for spawn in SPAWN.finditer(text):
        while at + 1 < len(scenes) and scenes[at + 1][0] < spawn.start():
            at += 1
        if scenes[at][0] > spawn.start():
            continue
        listed = out.setdefault(scenes[at][1], [])
        if spawn.group(1) not in listed:
            listed.append(spawn.group(1))
    if not out:
        raise FactNotFound("scene spawns: no scene sets dummyMonsterTYPE")
    return {"scenes": out}


class SceneSpawns(Model):
    """The ``scene_spawns`` record: each scene's number to the monsters its script spawns."""

    scenes: dict[str, list[str]]


SCENE_SPAWNS = Fact(
    name="scene_spawns",
    at=WHOLE_FILE,
    about="the monsters each map's own scene script spawns",
    read=read_scene_spawns,
    gives=SceneSpawns,
)
