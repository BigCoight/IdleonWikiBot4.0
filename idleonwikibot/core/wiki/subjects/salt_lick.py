"""``Module:SaltLick/data.json``: the Salt Lick's upgrades.

`SaltLickRepo` holds each upgrade: its text, the material it costs (the
screen's own column, two upgrades to each refinery salt), its base cost, its
cost growth, its bonus per level and its most levels. **A level costs
``floor(base * growth ** level)``** (the Salt Lick screen's own rule), so
``totalCost`` is that summed over every level.
"""

from __future__ import annotations

import json
import math
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.world3.salt_lick_repo import SaltLickRepo


def _upgrades(source: Source) -> list[dict[str, Any]]:
    out = []
    for one in source.repo(SaltLickRepo).as_list:
        base, growth, most = float(one.base_cost), float(one.cost_inc), int(one.max_level)
        out.append({
            "text": str(one.desc), "material": source.item_name(str(one.item)),
            "perLevel": one.base_bonus, "maxLevel": most, "baseCost": base, "costGrowth": growth,
            "totalCost": sum(math.floor(base * growth**level) for level in range(most)),
        })
    return out


def salt_lick_data(source: Source, version: str) -> DataPage:
    """The Salt Lick's upgrades, in the game's order."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": _upgrades(source),
    }
    return DataPage(
        title="Module:SaltLick/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="SaltLick-data.json",
    )
