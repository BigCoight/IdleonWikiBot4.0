"""``Module:Stamps/data.json``: every stamp by category, with its bonus by level.

The stamps are `ItemRepo` items whose type ends in ``Stamp`` (Combat, Skills,
Misc). Each carries the game's text (``+{ Base Damage``) and the curve its
``{`` stands for at each level (`StampData.bonus_curve`, the stamp's own
scaling), which ``Module:Stamps`` fills and gives a level box. The order is the
game's: the stamp's internal key (``StampA1``, ``StampB12``) by letter, then
number.
"""

from __future__ import annotations

import json
import re
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    fitted_curve,
)
from idleonwikibot.models.common.level_curve import LevelCurve
from idleonwikibot.repos.item.item_repo import ItemRepo

#: The stamps' categories, in the order the Stamps screen shows them.
CATEGORIES = ("Combat Stamp", "Skills Stamp", "Misc Stamp")

_KEY = re.compile(r"^Stamp([A-Z])(\d+)$")


def _order(internal: str) -> tuple[str, int]:
    found = _KEY.match(internal)
    return (found.group(1), int(found.group(2))) if found else ("~", 0)


def stamp_rows(source: Source) -> dict[str, list[dict[str, Any]]]:
    """Each category's stamps: name, internal name, the game's text and its curve."""
    out: dict[str, list[dict[str, Any]]] = {kind: [] for kind in CATEGORIES}
    items = [one for one in source.repo(ItemRepo).as_list
             if str(getattr(one.specific, "type", "") or "") in out]
    for one in sorted(items, key=lambda item: _order(str(item.internal_name))):
        data = one.specific.stamp_data
        curve = data.bonus_curve if data is not None else None
        row: dict[str, Any] = {
            "name": str(one.display_name).replace("_", " "),
            "internal": str(one.internal_name),
            "text": str(one.specific.bonus or "").replace("_", " "),
        }
        drawn = fitted_curve(curve) if isinstance(curve, LevelCurve) else None
        if drawn is not None:
            row["curve"] = drawn
        out[str(one.specific.type)].append(row)
    return out


def stamps_data(source: Source, version: str) -> DataPage:
    """Every stamp by category, in the game's order."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "stamps": stamp_rows(source),
    }
    return DataPage(
        title="Module:Stamps/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Stamps-data.json",
    )
