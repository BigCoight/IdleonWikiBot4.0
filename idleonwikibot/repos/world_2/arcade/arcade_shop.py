"""ArcadeShop: each bonus of the gold ball shop with its price by level and its cost to max."""

from __future__ import annotations

from idleonwikibot.models.world_2.arcade.arcade_shop_bonus import ArcadeShopRow
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_2.arcade.arcade_bonus_price_repo import (
    ArcadeBonusPriceRepo,
    ArcadeCostToMaxReducedRepo,
    ArcadeCostToMaxRepo,
    ArcadeMaxBonusRepo,
    ArcadeTopBonusRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_shop_bonus_repo import ArcadeShopBonusRepo


class ArcadeShop(Combined[ArcadeShopRow]):
    """`ArcadeShopBonusRepo`'s bonuses with ``ArcadeCost`` as one column, the gold balls to max, and the
    bonus at its last gold ball level and at the shop's top."""

    primary = ArcadeShopBonusRepo
    joins = (
        Join(ArcadeBonusPriceRepo, into="cost"),
        Join(ArcadeCostToMaxRepo, rename={"total": "cost_to_max"}),
        Join(ArcadeCostToMaxReducedRepo, rename={"total": "cost_to_max_reduced"}),
        Join(ArcadeMaxBonusRepo, drop=("level",), rename={"value": "max_bonus"}),
        Join(ArcadeTopBonusRepo, drop=("level",), rename={"value": "top_bonus"}),
    )
