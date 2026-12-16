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
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.daily_gifts.daily_gift_row_repos import (
    DailyGiftBoxRepo,
    DailyGiftPlushieLevelRepo,
    DailyGiftRewardRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftLevelCopiesRepo,
    DailyGiftOddsCapeOwnedRepo,
    DailyGiftOddsHatOwnedRepo,
    DailyGiftOddsNametagOwnedRepo,
    DailyGiftOddsRepo,
    DailyGiftQuantityRepo,
)


class DailyGiftRewardChancesRow(DailyGiftReward):
    """A set's reward with its chance in a gift box, on a fresh account, and once the set's hat, cape
    or nametag (at the copies the rule asks for) is owned."""

    chance: float | None = None
    chance_hat_owned: float | None = None
    chance_cape_owned: float | None = None
    chance_nametag_owned: float | None = None


class DailyGiftRewardChances(Combined[DailyGiftRewardChancesRow]):
    """Each set's rewards with their chances."""

    primary = DailyGiftRewardRepo
    place = Place("Daily Gifts", plumbing=True)
    joins = (Join(DailyGiftOddsRepo, drop=RULE_NAMED, rename={"value": "chance"}),
             Join(DailyGiftOddsHatOwnedRepo, drop=RULE_NAMED, rename={"value": "chance_hat_owned"}),
             Join(DailyGiftOddsCapeOwnedRepo, drop=RULE_NAMED, rename={"value": "chance_cape_owned"}),
             Join(DailyGiftOddsNametagOwnedRepo, drop=RULE_NAMED, rename={"value": "chance_nametag_owned"}))


class DailyGiftBoxQuantitiesRow(DailyGiftBox):
    """A box type with how many rewards it gives."""

    quantity: float | None = None


class DailyGiftBoxQuantities(Combined[DailyGiftBoxQuantitiesRow]):
    """Each box type with how many rewards it gives."""

    primary = DailyGiftBoxRepo
    place = Place("Daily Gifts", plumbing=True)
    joins = (Join(DailyGiftQuantityRepo, drop=RULE_NAMED, rename={"value": "quantity"}),)


class DailyGiftPlushieLevelsCopiesRow(DailyGiftPlushieLevel):
    """A plushie level with the copies it needs."""

    copies: float | None = None


class DailyGiftPlushieLevelsCopies(Combined[DailyGiftPlushieLevelsCopiesRow]):
    """Each plushie level with the copies it needs."""

    primary = DailyGiftPlushieLevelRepo
    place = Place("Daily Gifts", plumbing=True)
    joins = (Join(DailyGiftLevelCopiesRepo, drop=RULE_NAMED, rename={"value": "copies"}),)
