"""``Module:Construction/data.json``: the Construction board's flag requirements.

`ConstructionFlagSlotRepo` holds every slot of the main board and the tiny
columns, each with its row, column and the flag requirement the board shows
(``WorkbenchStuff("FlagReq", slot)``). Each slot is ``{"requirement": n}``, or
``{"open": true}`` for one a new account starts with open.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.world3.construction_flag_slot_repo import (
    ConstructionFlagSlotRepo,
)


def _board(source: Source, kind: str) -> list[list[Any]]:
    """The board's slots as rows, top to bottom, each left to right."""
    rows: dict[int, dict[int, Any]] = {}
    for one in source.repo(ConstructionFlagSlotRepo).as_list:
        if one.board == kind:
            slot = {"open": True} if one.requirement is None else {"requirement": one.requirement}
            rows.setdefault(one.row, {})[one.column] = slot
    return [[cells[column] for column in sorted(cells)] for _row, cells in sorted(rows.items())]


def construction_data(source: Source, version: str) -> DataPage:
    """The main board's and the tiny columns' flag requirements."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "flags": _board(source, "main"),
        "tinyFlags": _board(source, "tiny"),
    }
    return DataPage(
        title="Module:Construction/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Construction-data.json",
    )
