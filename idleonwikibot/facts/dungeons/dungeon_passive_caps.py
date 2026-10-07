"""The most level a Dungeon passive and a Flurbo passive can be bought to.

The dungeon screen buys a passive level only while it is under the cap:
``100>DungUpg[1][i]`` for the dungeon's own passives (``DungPassiveStats``) and
``50>DungUpg[5][i]`` for the Flurbo shop's (``DungPassiveStats2``). The same
caps are the screen's ``"#" + level + "/100"`` and ``"/50"``. No table holds
them.
"""

from __future__ import annotations

from typing import Any

from pydantic import RootModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces, Same


def _record(holes: dict[str, Any]) -> Record:
    return {"Dungeon": holes["dungeon"], "Flurbo": holes["flurbo"]}


class DungeonPassiveCapsRecord(RootModel[dict[str, int]]):
    """The ``dungeon_passive_caps`` record: each passive set's most levels, by source."""


#: Each source's levels are in their own row of ``DungUpg``: the dungeon's own
#: passives in row 1, the Flurbo shop's in row 5. Every guard on a row must name
#: the same cap.
DUNGEON_PASSIVE_CAPS = Fact(
    name="dungeon_passive_caps",
    at=WHOLE_FILE,
    about="the most level a Dungeon and a Flurbo passive can be bought to",
    read=Pieces(
        anchor=Literal("DungUpg"),
        pieces=(Same("$dungeon > DungUpg[1][$_]"), Same("$flurbo > DungUpg[5][$_]")),
        holes={"dungeon": Int(1, 10_000), "flurbo": Int(1, 10_000)},
        record=_record,
    ),
    gives=DungeonPassiveCapsRecord,
)
