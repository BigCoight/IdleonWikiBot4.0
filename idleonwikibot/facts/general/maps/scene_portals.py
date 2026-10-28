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

Each scene's body is walked on the syntax tree in the code's order.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.scenes import ScenePortals
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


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
    read=ScenePortals(portal_type=47),
    gives=ScenePortalsRecord,
    place=Place("Maps"),
)
