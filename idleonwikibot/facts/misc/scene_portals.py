"""Each map's exits and the portals its scene makes, from the scenes' own code.

A scene's ``init`` lists its exits in ``_PortalsXY``, one entry each, in the
order of the map's ``SceneTransitions``::

    this._dummyList = [], this._dummyList.push(74), this._dummyList.push(308),
    this._dummyList.push(9), ... getValueForScene(SceneEvents_n, "_PortalsXY").push(this._dummyList)

an entry being the exit's x, y and the transition's destination number. It
makes a portal (actor type 47) for an exit with the portal's settings pushed
just before, the first being its ``_PortalID``::

    dummyActor = [], dummyActor.push(0), dummyActor.push(1), ...
    createRecycledActor(getActorType(47), 884, 506, 2)

The portal behaviour gates the portal on ``KillsLeft2Advance[map][_PortalID]``,
the map's ``MapDetails[map][0][_PortalID]`` kills; ``-1`` is no requirement.

The record keeps, per scene, every exit's numbers and every portal's position
and ID, each in the order the scene writes them. A position or ID the scene
computes rather than writes is ``None``. Which portal is which exit is the
repository's to settle.
"""

from __future__ import annotations

import re
from typing import cast

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.scene_code import _scene_bodies
from idleonwikibot.models.base import Model

#: The actor type a portal is.
PORTAL_TYPE = 47

EXIT = re.compile(
    rb"this\._dummyList=\[\],((?:this\._dummyList\.push\([^)]*\),)+)"
    rb'c\.getValueForScene\(a\.engine\.getGameAttribute\("SceneEvents_n"\),"_PortalsXY"\)\.push'
)
PUSHED = re.compile(rb"push\(([^)]*)\)")
#: Emptying the settings list, pushing a setting, and making a portal, as the scene writes them.
EVENT = re.compile(
    rb"(?P<reset>\.dummyActor=\w+(?=,))"
    rb'|(?P<push>getGameAttribute\("dummyActor"\)\.push\((?P<value>[^()]*(?:\([^()]*\))?[^()]*)\))'
    rb"|(?P<make>createRecycledActor\(c\.getActorType\(" + str(PORTAL_TYPE).encode() + rb"\),(?P<x>[^,]+),(?P<y>[^,]+),)"
)


class _Tree:
    """The parsed bundle as the scene helpers read it: they ask only for its root."""

    def __init__(self, root: Node) -> None:
        self.root_node = root


def _number(text: bytes) -> float | None:
    try:
        return float(text.decode("utf-8", "replace"))
    except ValueError:
        return None


def _scene(body: bytes) -> dict[str, list[list[float | None]]]:
    exits = [[_number(one) for one in PUSHED.findall(found)] for found in EXIT.findall(body)]
    portals: list[list[float | None]] = []
    held: list[bytes] = []
    for event in EVENT.finditer(body):
        if event.group("reset"):
            held = []
        elif event.group("push") is not None:
            held.append(event.group("value"))
        elif event.group("make"):
            portals.append([_number(event.group("x")), _number(event.group("y")), _number(held[0]) if held else None])
    return {"exits": exits, "portals": portals}


def read_scene_portals(root: Node, source: bytes) -> Record:
    """``{"scenes": {"<scene id>": {"exits": [...], "portals": [[x, y, id], ...]}}}``.

    Raises:
        FactNotFound: If no scene lists an exit.
    """
    scenes = {}
    for scene, start, end in _scene_bodies(cast(Tree, _Tree(root))):
        found = _scene(source[start:end])
        if found["exits"] or found["portals"]:
            scenes[str(scene)] = found
    if not any(one["exits"] for one in scenes.values()):
        raise FactNotFound("no scene lists an exit in _PortalsXY")
    return {"scenes": scenes}


class Scene(Model):
    """One value of ``ScenePortalsRecord.scenes``, by its key."""

    exits: list[list[float]]
    portals: list[list[float | None]]


class ScenePortalsRecord(Model):
    """The ``scene_portals`` record."""

    scenes: dict[str, Scene]


SCENE_PORTALS = Fact(
    name="scene_portals",
    at=WHOLE_FILE,
    about="each scene's exits and the portals it makes, with their portal IDs",
    read=read_scene_portals,
    gives=ScenePortalsRecord,
)
