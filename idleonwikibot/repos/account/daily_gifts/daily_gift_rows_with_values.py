"""The Daily Gifts rows joined with their rules' numbers: each reward's chance, each box's
quantity, each plushie level's copies."""

from __future__ import annotations

from idleonwikibot.models._core.rule_price import RULE_NAMED
from idleonwikibot.models.account.daily_gifts.daily_gift_rows import (
    DailyGiftBox,
    DailyGiftPlushieLevel,
    DailyGiftReward,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.account.daily_gifts.daily_gift_row_repos import (
    DailyGiftBoxRepo,
    DailyGiftPlushieLevelRepo,
    DailyGiftRewardRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftLevelCopiesRepo,
    DailyGiftOddsRepo,
    DailyGiftQuantityRepo,
)


class DailyGiftRewardChancesRow(DailyGiftReward):
    """A set's reward with its chance in a gift box, on a fresh account."""

    chance: float | None = None


class DailyGiftRewardChances(Combined[DailyGiftRewardChancesRow]):
    """Each set's rewards with their chances."""

    primary = DailyGiftRewardRepo
    joins = (Join(DailyGiftOddsRepo, drop=RULE_NAMED, rename={"value": "chance"}),)


class DailyGiftBoxQuantitiesRow(DailyGiftBox):
    """A box type with how many rewards it gives."""

    quantity: float | None = None


class DailyGiftBoxQuantities(Combined[DailyGiftBoxQuantitiesRow]):
    """Each box type with how many rewards it gives."""

    primary = DailyGiftBoxRepo
    joins = (Join(DailyGiftQuantityRepo, drop=RULE_NAMED, rename={"value": "quantity"}),)


class DailyGiftPlushieLevelsCopiesRow(DailyGiftPlushieLevel):
    """A plushie level with the copies it needs."""

    copies: float | None = None


class DailyGiftPlushieLevelsCopies(Combined[DailyGiftPlushieLevelsCopiesRow]):
    """Each plushie level with the copies it needs."""

    primary = DailyGiftPlushieLevelRepo
    joins = (Join(DailyGiftLevelCopiesRepo, drop=RULE_NAMED, rename={"value": "copies"}),)
