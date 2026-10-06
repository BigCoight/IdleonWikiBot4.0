"""The most level a Dungeon passive and a Flurbo passive can be bought to.

The dungeon screen buys a passive level only while it is under the cap:
``100>DungUpg[1][i]`` for the dungeon's own passives (``DungPassiveStats``) and
``50>DungUpg[5][i]`` for the Flurbo shop's (``DungPassiveStats2``). The same
caps are the screen's ``"#" + level + "/100"`` and ``"/50"``. No table holds
them.
"""

from __future__ import annotations

import re

from pydantic import RootModel
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record

#: Which row of ``DungUpg`` holds each source's passive levels.
ROWS = {"Dungeon": 1, "Flurbo": 5}

_GUARD = re.compile(r'(\d+)>\w+\.asNumber\(\w+\.engine\.getGameAttribute\("DungUpg"\)\[(\d+)\]\[')


def read_dungeon_passive_caps(root: Node, source: bytes) -> Record:
    """``{"Dungeon": n, "Flurbo": m}``: each source's most passive level.

    Raises:
        FactNotFound: If a source's levels are bought under no cap, or under
            more than one.
    """
    return read_caps_in(text_of(root, source))


def read_caps_in(text: str) -> Record:
    """:func:`read_dungeon_passive_caps` on the code's text."""
    caps: dict[int, set[int]] = {}
    for cap, row in _GUARD.findall(text):
        caps.setdefault(int(row), set()).add(int(cap))
    out: dict[str, int] = {}
    for name, row in ROWS.items():
        found = caps.get(row, set())
        if len(found) != 1:
            raise FactNotFound(f"DungUpg[{row}] ({name} passives) is bought under {sorted(found) or 'no'} cap(s)")
        out[name] = found.pop()
    return out


class DungeonPassiveCapsRecord(RootModel[dict[str, int]]):
    """The ``dungeon_passive_caps`` record: each passive set's most levels, by source."""


DUNGEON_PASSIVE_CAPS = Fact(
    name="dungeon_passive_caps",
    at=WHOLE_FILE,
    about="the most level a Dungeon and a Flurbo passive can be bought to",
    read=read_dungeon_passive_caps,
    gives=DungeonPassiveCapsRecord,
)
