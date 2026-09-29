"""``Module:Farming/data.json``: Farming's seeds, land ranks and stickers.

- **Seeds** (`FarmingSeedRepo`): name, the crops each seed can grow (the first and
  last crop id), the Farming level it needs and its base chance to evolve.
- **Land ranks** (`FarmingLandRankUpgradeRepo`): each upgrade, the rank it needs, its
  value and the game's text.
- **Stickers** (`FarmingStickerRepo`): each sticker, the seed it comes from and the
  game's text.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world6.farming_land_rank_upgrade_repo import (
    FarmingLandRankUpgradeRepo,
)
from idleonwikibot.repos.world6.farming_seed_repo import FarmingSeedRepo
from idleonwikibot.repos.world6.farming_sticker_repo import FarmingStickerRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def farming_data(source: Source, version: str) -> DataPage:
    """Farming's seeds, land ranks and stickers."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "seeds": [
            {
                "name": said(one.name),
                "seed": one.seed_id,
                "crops": one.crop_id_max - one.crop_id_min + 1,
                "level": one.level_req,
                "evolve": one.next_crop_chance,
            }
            for _key, one in source.repo(FarmingSeedRepo).items()
        ],
        "landRanks": [
            {
                "index": one.index,
                "name": said(one.name),
                "rank": one.rank_required,
                "value": one.value,
                "text": said(one.description),
                "curveMost": one.curve_most,
                "curveHalf": one.curve_half,
            }
            for _key, one in source.repo(FarmingLandRankUpgradeRepo).items()
        ],
        "stickers": [
            {
                "index": one.index,
                "name": said(one.name),
                "seed": said(one.seed),
                "perSticker": one.value_per_sticker,
                "text": said(one.description),
            }
            for _key, one in source.repo(FarmingStickerRepo).items()
        ],
    }
    return DataPage(
        title="Module:Farming/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Farming-data.json",
    )
