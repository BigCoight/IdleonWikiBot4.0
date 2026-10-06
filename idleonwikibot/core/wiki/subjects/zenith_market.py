"""``Module:ZenithMarket/data.json``: the Zenith Market.

`ZenithMarketUpgradeRepo` holds the market's purchases in the game's order: name, the
cost to unlock, the most levels, the bonus per level and the game's text,
marks and all. A `}` in the text is a multiplier: 1 plus the bonus per level
in hundredths, per level. `ZenithMarketCostFacts` prices every level from the
game's rule: ``costToMax`` is each level's cost, from none to the most, summed,
and ``costFormula`` a level's cost at level ``L`` in the calculator gadget's
language, written from the same rule.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.cost_formula import floored_below, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.facts.world7.zenith_market_cost import ZENITH_MARKET_COST
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.zenith_market_cost import ZenithMarketCost
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world7.zenith_market_upgrade_repo import ZenithMarketUpgradeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def cost_formula(rule: ZenithMarketCost, base: float, growth: float) -> str:
    """The cost of the next level at level ``L``: ``rule``'s ``L + base × growth^L``, floored below its line."""
    return floored_below(f"L + {number(base)} * pow({number(growth)}, L)", float(rule.floor_below))


def zenith_market_data(source: Source, version: str) -> DataPage:
    """The Zenith Market's purchases."""
    rule = source.repo(published(ZENITH_MARKET_COST)).row()
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "purchases": [
            {"name": said(one.name), "unlockCost": one.unlock_cost, "maxLevel": one.max_level,
             "perLevel": one.bonus_per_level, "costExponent": one.cost_exponent, "text": said(one.description),
             "costToMax": rule.to_max(one.unlock_cost, one.cost_exponent, one.max_level) if rule else None,
             "costFormula": cost_formula(rule, float(one.unlock_cost), float(one.cost_exponent)) if rule else None}
            for _key, one in source.repo(ZenithMarketUpgradeRepo).items()
        ],
    }
    return DataPage(
        title="Module:ZenithMarket/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="ZenithMarket-data.json",
    )
