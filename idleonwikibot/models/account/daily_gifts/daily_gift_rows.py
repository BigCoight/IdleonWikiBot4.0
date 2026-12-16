"""Rows the Daily Gifts rules run on: a set's reward slots, the calendar's box types, a plushie's levels."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.currency import Currency
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.account.daily_gifts.daily_gift_plushie import PlushieLevelBonus


class DailyGiftReward(Model):
    """A place of `RewardOdds` in a set: `RewardOdds(set, slot)` is the chance of the set's reward
    at that place (`DailyGiftSet.rewards`)."""

    set: Count
    slot: Count

    def render(self) -> str:
        return f"set {self.set} slot {self.slot}"


class DailyGiftBox(Model):
    """A gift box type the calendar draws (0 to its most type): `RewardQTY(box)` is how many it gives."""

    box: Count

    def render(self) -> str:
        return f"box {self.box}"


class DailyGiftPlushieLevel(Model):
    """A plushie's level and its bonus: `PlushieLvREQ(level)` is how many copies the level needs."""

    plushie: Count
    level: Count
    bonus: PlushieLevelBonus

    def render(self) -> str:
        return f"plushie {self.plushie} level {self.level}"


class DailyGiftRewardChance(DailyGiftReward):
    """A set's reward with its chance in a gift box, on a fresh account, and once the set's hat, cape
    or nametag (at the copies the rule asks for) is owned."""

    chance: float | None = None
    chance_hat_owned: float | None = None
    chance_cape_owned: float | None = None
    chance_nametag_owned: float | None = None


class DailyGiftBoxQuantity(DailyGiftBox):
    """A box type with how many rewards it gives."""

    quantity: float | None = None


class DailyGiftPlushieLevelCopies(DailyGiftPlushieLevel):
    """A plushie level with the copies it needs."""

    copies: float | None = None


class DailyGiftMiscDraw(Model):
    """What a gift box's ``Misc`` reward gives: ``first`` at ``chance``, else ``second``, each with
    the fewest and most it gives (`daily_gift_misc_reward`)."""

    chance: float
    first: Currency
    first_least: int
    first_most: int
    second: Currency
    second_least: int
    second_most: int

    def render(self) -> str:
        return "Misc"
