"""``Module:Construction/data.json``: the board's flag requirements, and the Tiny and Jewel Cog tiers.

`ConstructionFlagSlotRepo` holds every slot of the main board and the tiny
columns, each with its row, column and the flag requirement the board shows
(``WorkbenchStuff("FlagReq", slot)``). Each slot is ``{"requirement": n}``, or
``{"open": true}`` for one a new account starts with open.

`TinyCogRollFacts` holds how a new Tiny Cog is rolled; ``tinyCogs`` gives each
tier's chance with no bonus to the roll (T1 first), and how many kinds a cog
can be, each as likely; ``bonuses`` (`TinyCogBonusFacts`) each kind's label and
its multiplier at each tier, ``1 + SmallCogBonus / 100``.

`JewelCogTierFacts` holds each Jewel Cog tier: ``jewelCogs`` gives its name, the
chance a new cog stops at it and reaches it or better, and the boost it rolls
(none on the first tier).

``boostCogs`` (`BoostCogTierRepo`) gives each cog tier's chance of a boost and,
given one, each area's chance (by the cog's name for it) and each stat's chance
and range. ``refineryRanks`` (`RefinerySaltRankRepo`) gives each salt rank's
cost multiplier, power per cycle and power cap; ``salts`` (`RefineryCostRepo`,
`RefineryUnlockFacts`) each salt's materials and what it costs to unlock. A salt
whose materials include the game's ``FillerMaterial`` is not released and is
left out.

``basicCogs`` (`BasicCogTierRepo`, `BasicCogBodyFacts`) gives each cog tier's
name, the Construction level it starts at and its highest body suffix, and each
body's code and name (the broken one first, then one stat, then more).
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.facts.world3.tiny_cog_roll import TINY_COG_ROLL
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world3.basic_cog_repo import BasicCogBodyFacts, BasicCogTierRepo
from idleonwikibot.repos.world3.boost_cog_tier_repo import BoostCogTierRepo
from idleonwikibot.repos.world3.construction_flag_slot_repo import (
    ConstructionFlagSlotRepo,
)
from idleonwikibot.repos.world3.jewel_cog_tier_facts import JewelCogTierFacts
from idleonwikibot.repos.world3.refinery_cost_repo import RefineryCostRepo
from idleonwikibot.repos.world3.refinery_salt_rank_repo import RefinerySaltRankRepo
from idleonwikibot.repos.world3.refinery_unlock_facts import RefineryUnlockFacts
from idleonwikibot.repos.world3.tiny_cog_bonus_facts import TinyCogBonusFacts


def _board(source: Source, kind: str) -> list[list[Any]]:
    """The board's slots as rows, top to bottom, each left to right."""
    rows: dict[int, dict[int, Any]] = {}
    for one in source.repo(ConstructionFlagSlotRepo).as_list:
        if one.board == kind:
            slot = {"open": True} if one.requirement is None else {"requirement": one.requirement}
            rows.setdefault(one.row, {})[one.column] = slot
    return [[cells[column] for column in sorted(cells)] for _row, cells in sorted(rows.items())]


def _tiny_cogs(source: Source) -> dict[str, Any]:
    roll = source.repo(published(TINY_COG_ROLL)).row()
    assert roll is not None, "the tiny_cog_roll code fact is missing: run extract --facts-only"
    bonuses: dict[int, dict[str, Any]] = {}
    for one in source.repo(TinyCogBonusFacts).as_list:
        kind = bonuses.setdefault(one.kind, {"label": one.label, "multipliers": []})
        kind["multipliers"].append(1 + one.bonus / 100)
    return {
        "kinds": roll.kinds,
        "tiers": [{"tier": at, "chance": chance} for at, chance in enumerate(roll.tier_chances(), start=1)],
        "bonuses": [bonuses[kind] for kind in sorted(bonuses)],
    }


def _jewel_cogs(source: Source) -> list[dict[str, Any]]:
    tiers = source.repo(JewelCogTierFacts).as_list
    assert tiers, "the jewel_cog_roll code fact is missing: run extract --facts-only"
    return [
        {"name": one.name, "chance": one.chance, "chanceOrBetter": one.chance_or_better,
         "boost": [one.boost_low, one.boost_high] if one.boost_low is not None else None}
        for one in tiers
    ]


#: The game's placeholder material: a salt that asks for it is not released.
FILLER = "FillerMaterial"


def _boost_cogs(source: Source) -> list[dict[str, Any]]:
    return [
        {"name": one.name, "boostChance": one.boost_chance,
         "areas": [{"area": a.area, "name": a.name, "chance": a.chance} for a in one.areas],
         "stats": [{"label": s.label, "chance": s.chance, "range": [s.low, s.high]} for s in one.stats]}
        for one in source.repo(BoostCogTierRepo).as_list
    ]


def _basic_cogs(source: Source) -> dict[str, Any]:
    return {
        "tiers": [{"name": one.name, "fromLevel": one.from_level, "most": one.most}
                  for one in source.repo(BasicCogTierRepo).as_list],
        "bodies": [{"code": one.code, "name": one.name, "rank": one.rank}
                   for one in source.repo(BasicCogBodyFacts).as_list],
    }


def _salts(source: Source) -> list[dict[str, Any]]:
    unlocks = source.repo(RefineryUnlockFacts)
    out: list[dict[str, Any]] = []
    for index, one in enumerate(source.repo(RefineryCostRepo).as_list):
        if any(str(part.item) == FILLER for part in one.cost):
            continue
        unlock = unlocks.get(str(index))
        out.append({
            "salt": source.item_name(str(one.name)),
            "costs": [{"item": source.item_name(str(part.item)), "quantity": part.quantity} for part in one.cost],
            "unlock": unlock.cost if unlock is not None and unlock.cost else None,
            "unlockSalt": out[-1]["salt"] if out and unlock is not None and unlock.cost else None,
        })
    return out


def construction_data(source: Source, version: str) -> DataPage:
    """The main board's and the tiny columns' flag requirements, and the Tiny and Jewel Cog tiers."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "flags": _board(source, "main"),
        "tinyFlags": _board(source, "tiny"),
        "tinyCogs": _tiny_cogs(source),
        "jewelCogs": _jewel_cogs(source),
        "boostCogs": _boost_cogs(source),
        "basicCogs": _basic_cogs(source),
        "refineryRanks": [
            {"rank": one.rank, "costMulti": one.cost_multiplier, "perCycle": one.power_per_cycle, "cap": one.power_cap}
            for one in source.repo(RefinerySaltRankRepo).as_list
        ],
        "salts": _salts(source),
    }
    return DataPage(
        title="Module:Construction/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Construction-data.json",
    )
