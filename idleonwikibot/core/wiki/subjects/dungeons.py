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
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.dungeons.dungeon_enhancement_repo import DungeonEnhancementRepo
from idleonwikibot.repos.dungeons.dungeon_flurbo_shop_repo import DungeonFlurboShopRepo
from idleonwikibot.repos.dungeons.dungeon_party_drop_repo import DungeonPartyDropRepo
from idleonwikibot.repos.dungeons.dungeon_rank_repo import DungeonRankRepo
from idleonwikibot.repos.dungeons.dungeon_trait_repo import DungeonTraitRepo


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
    }
    return DataPage(
        title="Module:Dungeons/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Dungeons-data.json",
    )
