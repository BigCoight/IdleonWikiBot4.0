"""``Module:Tome/data.json``: the tome's lines and the account level each unlocks at."""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    name_key,
)
from idleonwikibot.repos.misc.tome_line_repo import TomeLineRepo


def tome_level(position: int) -> int:
    """The account level a tome line unlocks at, by its place in the list.

    The game's own `Summoning.TomeLvReq`, which reproduces every one of the
    118 levels the wiki lists by hand::

        40t + 5max(0, t-35) + 10max(0, t-60) + 10max(0, t-80) + 15max(0, t-100) + 350

    **Worth publishing rather than typing** because a line added in the middle
    moves the level of every line after it, which by hand is an edit to the
    whole table.

    Copied rather than read from the bundle, so a build that moves a breakpoint
    leaves this stale; `tests` holds the check against the extracted logic.
    """
    return (
        40 * position
        + 5 * max(0, position - 35)
        + 10 * max(0, position - 60)
        + 10 * max(0, position - 80)
        + 15 * max(0, position - 100)
        + 350
    )


def tome_rows(source: Source) -> list[dict[str, Any]]:
    """Every line the tome scores, in the order the interface lists them."""
    rows: list[dict[str, Any]] = []
    for key, one in source.repo(TomeLineRepo).items():
        rows.append(
            {
                "name": str(key),
                "nameKey": name_key(str(key)),
                "position": one.ui_position,
                "unlockLevel": tome_level(int(one.ui_position)),
                "keyQuantity": one.key_quantity,
                "totalValue": one.total_value,
                "scaling": str(one.scaling),
                "scalingId": one.scaling_id,
            }
        )
    rows.sort(key=lambda row: row["position"])
    return rows


def tome_data(source: Source, version: str) -> DataPage:
    """The tome's lines, one row each."""
    rows = tome_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "lines": len(rows),
        },
        "lines": rows,
    }
    return DataPage(
        title="Module:Tome/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Tome-data.json",
    )
