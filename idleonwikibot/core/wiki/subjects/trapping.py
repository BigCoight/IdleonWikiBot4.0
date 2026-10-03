"""``Module:Trapping/data.json``: the trap box types and which a trap can choose.

`TrappingTrapBoxRepo` holds the box types (``TrapBoxInfo``), each named after
the trap that first unlocks it, with its tiers: how long, and the quantity,
experience and shiny multipliers. **A trap lets the player choose box types 1
to its own** (the Place Trap screen's arrows stop at the equipped trap's
``ID``), and `ItemRepo` links each trap to its own box: ``traps`` gives each
trap item's box number.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.item.trapping_trap_box_repo import TrappingTrapBoxRepo

#: A tier's time is in seconds.
SECONDS_PER_MINUTE = 60


def _boxes(source: Source) -> list[dict[str, Any]]:
    return [
        {
            "box": at,
            "name": str(one.display_name),
            "tiers": [
                {"minutes": tier.time / SECONDS_PER_MINUTE, "qty": tier.qty_x, "xp": tier.exp_x, "shiny": tier.shiny_x}
                for tier in one.times
            ],
        }
        for at, one in enumerate(source.repo(TrappingTrapBoxRepo).as_list, start=1)
    ]


def _traps(source: Source, boxes: list[dict[str, Any]]) -> dict[str, int]:
    """Each trap item's own box number, by the item's internal name."""
    numbered = {one["name"]: one["box"] for one in boxes}
    found = {}
    for key, item in source.repo(ItemRepo).items():
        box = getattr(item.specific, "trap_box", None)
        if box is not None and str(box.display_name) in numbered:
            found[str(key)] = numbered[str(box.display_name)]
    return found


def trapping_data(source: Source, version: str) -> DataPage:
    """The box types and each trap's box."""
    boxes = _boxes(source)
    # Each box's owner: the trap it is named after, the first to unlock it.
    names = {str(item.display_name): str(key) for key, item in source.repo(ItemRepo).items()}
    for box in boxes:
        box["owner"] = names.get(box["name"])
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "boxes": boxes,
        "traps": _traps(source, boxes),
    }
    return DataPage(
        title="Module:Trapping/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Trapping-data.json",
    )
