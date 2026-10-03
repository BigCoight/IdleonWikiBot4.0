"""``Module:Construction/data.json``: the board's flag requirements, and the Tiny and Jewel Cog tiers.

`ConstructionFlagSlotRepo` holds every slot of the main board and the tiny
columns, each with its row, column and the flag requirement the board shows
(``WorkbenchStuff("FlagReq", slot)``). Each slot is ``{"requirement": n}``, or
``{"open": true}`` for one a new account starts with open.

`TinyCogRollRepo` holds how a new Tiny Cog is rolled; ``tinyCogs`` gives each
tier's chance with no bonus to the roll (T1 first), and how many kinds a cog
can be, each as likely.

`JewelCogTierRepo` holds each Jewel Cog tier: ``jewelCogs`` gives its name, the
chance a new cog stops at it and reaches it or better, and the boost it rolls
(none on the first tier).
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.world3.construction_flag_slot_repo import (
    ConstructionFlagSlotRepo,
)
from idleonwikibot.repos.world3.jewel_cog_tier_repo import JewelCogTierRepo
from idleonwikibot.repos.world3.tiny_cog_roll_repo import ONLY, TinyCogRollRepo


def _board(source: Source, kind: str) -> list[list[Any]]:
    """The board's slots as rows, top to bottom, each left to right."""
    rows: dict[int, dict[int, Any]] = {}
    for one in source.repo(ConstructionFlagSlotRepo).as_list:
        if one.board == kind:
            slot = {"open": True} if one.requirement is None else {"requirement": one.requirement}
            rows.setdefault(one.row, {})[one.column] = slot
    return [[cells[column] for column in sorted(cells)] for _row, cells in sorted(rows.items())]


def _tiny_cogs(source: Source) -> dict[str, Any]:
    roll = source.repo(TinyCogRollRepo).get(ONLY)
    assert roll is not None, "the tiny_cog_roll code fact is missing: run extract --facts-only"
    return {
        "kinds": roll.kinds,
        "tiers": [{"tier": at, "chance": chance} for at, chance in enumerate(roll.tier_chances(), start=1)],
    }


def _jewel_cogs(source: Source) -> list[dict[str, Any]]:
    tiers = source.repo(JewelCogTierRepo).as_list
    assert tiers, "the jewel_cog_roll code fact is missing: run extract --facts-only"
    return [
        {"name": one.name, "chance": one.chance, "chanceOrBetter": one.chance_or_better,
         "boost": [one.boost_low, one.boost_high] if one.boost_low is not None else None}
        for one in tiers
    ]


def construction_data(source: Source, version: str) -> DataPage:
    """The main board's and the tiny columns' flag requirements, and the Tiny and Jewel Cog tiers."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "flags": _board(source, "main"),
        "tinyFlags": _board(source, "tiny"),
        "tinyCogs": _tiny_cogs(source),
        "jewelCogs": _jewel_cogs(source),
    }
    return DataPage(
        title="Module:Construction/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Construction-data.json",
    )
