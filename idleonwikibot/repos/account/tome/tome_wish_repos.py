"""The Tome's tiers, and the Glimmerwick Candle's chance to come true at each.

The candle's wish reads the Tome screen's tier (``Thingies("TomeWish_chance")``): a number from 0,
each named by the candle's description, or below 0 for an account in no tier.
"""

from __future__ import annotations

from idleonwikibot.facts.account.tome.tome_wish import TIER, TOME_TIERS, TOME_WISH_RULES
from idleonwikibot.models._core.rule_price import RULE_NAMED
from idleonwikibot.models.account.tome.tome_tier import TomeTier
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.bound_rules import ValuedRepo
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule

#: The number the rule is run at for an account in no tier: it tests the tier below 0, so any reads alike.
NO_TIER = bot_parameter(-1, why="a probe of the rule's arm for a tier below 0, which any number below 0 reaches")


class TomeTierRepo(Repository[TomeTier]):
    """Each tier by its number, the description's names in their order, then no tier."""

    place = Place("Tome")

    def build(self) -> None:
        tiers = self.fact(TOME_TIERS)
        if tiers is None:
            return
        for tier, name in enumerate(tiers.tiers):
            self.add(str(tier), TomeTier(tier=tier, name=name))
        self.add(str(NO_TIER), TomeTier(tier=NO_TIER))


class TomeWishChanceRepo(ValuedRepo):
    """`TomeWish_chance`: the candle's chance to come true at each tier."""

    place = Place("Tome")
    declared = Rule(TOME_WISH_RULES, "TomeWish_chance", over=TomeTierRepo, terms=((TIER, "tier"),), mode=Mode.VALUED)


class TomeTierWishesRow(TomeTier):
    """A tier with the Glimmerwick Candle's chance to come true there."""

    chance: float | None = None


class TomeTierWishes(Combined[TomeTierWishesRow]):
    """Each tier with the candle's chance there."""

    primary = TomeTierRepo
    joins = (Join(TomeWishChanceRepo, drop=RULE_NAMED, rename={"value": "chance"}),)
