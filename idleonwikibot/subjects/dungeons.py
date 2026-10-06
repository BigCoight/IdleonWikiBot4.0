"""``Module:Dungeons/data.json``: the Dungeon ranks, party sizes, traits, Flurbo shop and enhancers.

- **Ranks** (`DungeonRankRepo`): every rank the game ships an icon for, 1 to
  the highest, with the icon's asset name. The game holds no table of ranks.
- **Party** (`DungeonPartyDropRepo`): the drop rate multiplier per member by
  party size, from the game's ``DropRate_Adjust``.
- **Traits** (`DungeonTraitRepo`): each trait set, the rank it opens at and its
  traits.
- **Shop** (`DungeonFlurboShopRepo`): each Flurbo shop item in the game's order,
  its item id, name, description, cost and whether it waits on the one before.
- **Enhancers** (`DungeonEnhancementRepo`): each enhancer tier's stats and ranges.
- **Passives** (`DungeonPassiveRepo`): the Dungeon's and the Flurbo shop's
  passive stats: each set's most level, and each passive's name, unit, curve
  (`DungeonPassive.bonus_curve`) and value at the most level, rounded to a
  tenth as the dungeon screen writes it.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.dungeons.dungeon_passive import (
    DungeonPassive,
    DungeonPassiveSet,
)
from idleonwikibot.repos.dungeons.dungeon_enhancement_repo import DungeonEnhancementRepo
from idleonwikibot.repos.dungeons.dungeon_flurbo_shop_repo import DungeonFlurboShopRepo
from idleonwikibot.repos.dungeons.dungeon_party_drop_repo import DungeonPartyDropRepo
from idleonwikibot.repos.dungeons.dungeon_passive_repo import DungeonPassiveRepo
from idleonwikibot.repos.dungeons.dungeon_rank_repo import DungeonRankRepo
from idleonwikibot.repos.dungeons.dungeon_trait_repo import DungeonTraitRepo


def _passive(one: DungeonPassive, most: int | None) -> dict[str, Any]:
    """One passive: its name, unit, curve and value at the most level."""
    curve = one.bonus_curve
    return {
        "name": str(one.effect),
        "unit": str(one.unit).replace("_", ""),
        **({"curve": drawn} if curve is not None and (drawn := fitted_curve(curve)) is not None else {}),
        **({"most": round(curve.at(most), 1)} if curve is not None and most is not None else {}),
    }


def _passives(source: Source) -> list[dict[str, Any]]:
    """Each source's passives, with the most level they are bought to."""
    out = []
    for one in source.repo(DungeonPassiveRepo).as_list:
        assert isinstance(one, DungeonPassiveSet)
        out.append({"source": one.source, "maxLevel": one.max_level,
                    "passives": [_passive(passive, one.max_level) for passive in one.passives]})
    return out


def dungeons_data(source: Source, version: str) -> DataPage:
    """The Dungeon ranks, party sizes, traits, Flurbo shop and enhancers."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "ranks": [{"rank": one.rank, "icon": one.icon} for one in source.repo(DungeonRankRepo).as_list],
        "party": [
            {"size": one.size, "multiplier": one.drop_rate_multiplier}
            for one in source.repo(DungeonPartyDropRepo).as_list
        ],
        "traits": [
            {"set": str(one.name), "rank": one.rank, "traits": [str(trait) for trait in one.traits]}
            for one in source.repo(DungeonTraitRepo).as_list
        ],
        "shop": [
            {"id": str(one.int_id), "item": source.item_name(str(one.int_id)), "name": str(one.display_name),
             "description": str(one.description), "cost": one.cost, "afterPrevious": bool(one.no_purchases)}
            for one in source.repo(DungeonFlurboShopRepo).as_list
        ],
        "enhancers": [
            {"tier": one.tier, "effect": str(one.effect), "range": [one.minimum, one.maximum]}
            for one in source.repo(DungeonEnhancementRepo).as_list
        ],
        "passives": _passives(source),
    }
    return DataPage(
        title="Module:Dungeons/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Dungeons-data.json",
    )
