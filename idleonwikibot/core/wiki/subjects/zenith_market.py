"""``Module:ZenithMarket/data.json``: the Zenith Market.

`ZenithMarketRepo` holds the market's purchases in the game's order: name, the
cost to unlock, the most levels, the bonus per level and the game's text,
marks and all. A `}` in the text is a multiplier: 1 plus the bonus per level
in hundredths, per level.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.zenith_market_repo import ZenithMarketRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def zenith_market_data(source: Source, version: str) -> DataPage:
    """The Zenith Market's purchases."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "purchases": [
            {"name": said(one.name), "unlockCost": one.unlock_cost, "maxLevel": one.max_level,
             "perLevel": one.bonus_per_level, "costExponent": one.cost_exponent, "text": said(one.description)}
            for _key, one in source.repo(ZenithMarketRepo).items()
        ],
    }
    return DataPage(
        title="Module:ZenithMarket/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="ZenithMarket-data.json",
    )
