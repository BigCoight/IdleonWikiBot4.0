"""The ``zenith_market_cost`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_7.zenith_market.zenith_market_cost import (
    ZENITH_MARKET_COST,
)
from idleonwikibot.models.world_7.zenith_market.zenith_market_cost import ZenithMarketCost
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class ZenithMarketCostFacts(OneRowFacts[ZenithMarketCost]):
    """``zenith_market_cost``, published as one row, ``zenith``: what a Zenith Market level costs: its
    level plus base times growth to the level.
    """

    source_fact = ZENITH_MARKET_COST
    key = "zenith"
    place = Place("Zenith Market")
