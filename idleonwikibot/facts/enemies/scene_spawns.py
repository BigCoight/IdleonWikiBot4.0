"""The monsters each map's own scene script spawns.

A map whose monster is not its AFK target places it from the scene's own events
(``scripts.SceneEvents_<n>``): the script sets ``dummyMonsterTYPE`` to the
monster's id and creates it, once per spawn point. The Royal Castle's
(``SceneEvents_160``, ``GrasslandsH``) spawns ``fm_rat``, Verminous, fifteen
times. A scene's number is its place in the scene table (``_scenes``).

Each ``dummyMonsterTYPE = "<id>"`` is the scene's whose class it sits in; an
assignment of computed code (the spawn helper's ``dummyMonsterTYPE = e``) is
none.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Behaviour, Collect
from idleonwikibot.facts.shapes.holes import Text
from idleonwikibot.facts.shapes.values import dug, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


def _scenes(groups: Json) -> Record:
    """Each scene's monsters, in the code's order, each once."""
    scenes: dict[str, Json] = {
        scene: list(dict.fromkeys(dug(one, str, "monster") for one in rows(found)))
        for scene, found in table(groups).items()
    }
    return {"scenes": scenes}


class SceneSpawns(Model):
    """The ``scene_spawns`` record: each scene's number to the monsters its script spawns."""

    scenes: dict[str, list[str]]


SCENE_SPAWNS = Fact(
    name="scene_spawns",
    at=WHOLE_FILE,
    about="the monsters each map's own scene script spawns",
    read=Collect(
        "dummyMonsterTYPE = $monster",
        holes={"monster": Text()},
        anchor=Name("dummyMonsterTYPE"),
        by=Behaviour("scripts.SceneEvents_"),
        record=_scenes,
    ),
    gives=SceneSpawns,
    place=Place("Enemies"),
)
