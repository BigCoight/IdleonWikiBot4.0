"""The Arcade page's Views and their rows: the shop's bonuses with their rules run, the buckets
grouped by tier, the odds totalled per reward, the levels past the gold balls with their
currency. Built for the build being sent, never exported; a View's row sits with it, since it
may carry what a stored model may not (the rule a page writes a formula from)."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import exact_levels
from idleonwikibot.facts.rules import GameRule
from idleonwikibot.facts.world7.table_rules import ARCADE_COST
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.earlier_value import EarlierValue
from idleonwikibot.models._core.text_marks import Unit, leading_mark, reworded
from idleonwikibot.models._core.types import Amount, Chance, Count, ItemId, Numeric
from idleonwikibot.models.world_2.arcade.arcade_currency import ArcadeCurrencyItem
from idleonwikibot.models.world_2.arcade.arcade_reward import picture_number
from idleonwikibot.repos._core.earlier_values import earlier_values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.world_2.arcade.arcade_bonus_cost_repo import (
    LEVEL,
    RULE,
    ArcadeBonusCostRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.world_2.arcade.arcade_bucket_draw_repo import panel_agrees
from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFacts
from idleonwikibot.repos.world_2.arcade.arcade_level_step_repo import ArcadeLevelStepRepo
from idleonwikibot.repos.world_2.arcade.arcade_odds_repo import ArcadeOddsRepo
from idleonwikibot.repos.world_2.arcade.arcade_overrides import (
    arcade_currencies,
    arcade_rotations,
)
from idleonwikibot.repos.world_2.arcade.arcade_reward import ArcadeReward


class ArcadeRewording(Model):
    """A bonus as an earlier build worded it, through the last rotation that showed it: its whole
    sentence, and what it did and its unit where those changed."""

    through: Count
    effect: str
    bonus: str | None = None
    unit: Unit | None = None

    @classmethod
    def of(cls, earlier: EarlierValue) -> ArcadeRewording:
        """The rewording one earlier value of a bonus's ``effect`` records."""
        changed = reworded(str(earlier.before), str(earlier.after))
        return cls(through=earlier.through, effect=str(earlier.before), bonus=changed.said, unit=changed.unit)

    def render(self) -> str:
        return f"through {self.through}: {self.effect}"


class ArcadeShopBonus(Model):
    """One bonus of the gold ball shop.

    ``max_level`` is the last level paid in gold balls (the first the cost rule prices on its
    own, as the next level's price is read at the level below it) and ``max_bonus`` the curve
    there; ``top_level`` is the shop's top, past the flat steps, and ``top_bonus`` the most the
    bonus reaches: ``max_bonus`` times what ``ArcadeBonus`` multiplies it by at the top, every
    companion the rule reads owned. ``cost_to_max`` sums ``ArcadeCost`` over the gold ball
    levels; ``cost_to_max_reduced`` is the same with the Gold Ball Stamp past its floor.
    """

    #: The bonus's place in the shop, from 1: what the wiki numbers its pictures by.
    order: Count
    #: The game's whole sentence, its mark left for the page to fill.
    effect: str
    #: What the bonus does: the sentence without its mark.
    bonus: str
    unit: Unit
    curve: LevelCurve | None
    max_level: Count
    top_level: Count
    max_bonus: Amount | None
    top_bonus: Amount | None
    cost_to_max: Amount
    cost_to_max_reduced: Amount
    #: ``ArcadeCost``, which the page writes the next level's price from.
    cost_rule: GameRule
    #: The bonus's earlier wordings, each through the last rotation that showed it.
    history: list[ArcadeRewording] = []

    class Meta:
        match_on = "order"

    def render(self) -> str:
        return f"{self.order}: {self.bonus} ({self.unit}), {self.cost_to_max:g} balls to {self.max_level}"


class ArcadeGrantShare(Model):
    """An item a reward hands out, and its share of the reward where it is one of several."""

    item: ItemId
    count: Count
    share: Chance


class ArcadeBucketReward(Model):
    """A reward a bucket draws: its chance by the code, the panel's figure where it differs,
    and what it hands out (items, account slots, currencies, gems, money, a placed picture or a
    portal)."""

    id: str
    #: The number of the reward's picture on the wiki.
    picture: Count
    #: How much one payout gives: a number on most rows, ``50xLV`` where it scales with a level.
    amount: str | None
    chance: Chance
    #: The bucket panel's chance, None where the panel does not list the reward.
    listed: Chance | None
    #: Whether the panel's figure is the code's chance written to the panel's decimals.
    panel_agrees: bool
    items: list[ArcadeGrantShare] = []
    slots: list[Count] = []
    currencies: list[str] = []
    gems: bool = False
    money: bool = False
    placed: str | None = None
    portal: str | None = None


class ArcadeBucket(Model):
    """One bucket's rewards."""

    tier: Count
    name: str | None
    rewards: list[ArcadeBucketReward]

    class Meta:
        match_on = "tier"

    def render(self) -> str:
        return f"{self.tier} {self.name}: {len(self.rewards)} rewards"


class ArcadeOddsItem(Model):
    """One item of a reward that hands out one of several, at its own expected count."""

    item: ItemId
    per_launch: Amount


class ArcadeOddsTotal(Model):
    """A reward's expected count per ball launched, its portals and jackpot included."""

    id: str
    picture: Count
    per_launch: Amount
    items: list[ArcadeOddsItem] = []

    class Meta:
        match_on = "id"

    def render(self) -> str:
        return f"{self.id}: {self.per_launch:g} per launch"


class ArcadeBeyondStep(Model):
    """One level every bonus reaches past its gold ball levels: its price, the currency the
    price is taken from (an item, or a name the game writes where no item holds it) and what the
    bonus is multiplied by there."""

    level: Count
    price: Amount
    multiplier: Numeric
    #: The item the currency counter counts, where one does.
    item: str | None = None
    #: The currency's name where no item holds it.
    name: str | None = None

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"{self.level}: {self.price:g} of {self.item or self.name}, x{self.multiplier:g}"


class ArcadeShopBonusView(View[ArcadeShopBonus]):
    """Each bonus of the gold ball shop, keyed by its order: its text read for its mark, its
    curve, its last gold ball level and the shop's top, and its costs (`ArcadeBonusCostRepo`).
    **A build whose cost rule is missing, or prices no level on its own, is a
    problem**, which holds the page."""

    place = Place("Arcade")

    bonuses: ArcadeBonusRepo
    costs: ArcadeBonusCostRepo
    steps: ArcadeLevelStepRepo

    def build(self) -> None:
        cost = self.rule(ARCADE_COST, RULE)
        if cost is None:
            self.version.problem(f"{type(self).__name__}: no {ARCADE_COST.name} in this build's facts")
            return
        priced_alone = exact_levels(cost.expression, LEVEL)
        if not priced_alone:
            self.version.problem(f"{ARCADE_COST.name}: no level priced on its own, so no last gold ball level")
            return
        gold = min(priced_alone)
        top = self.steps.as_list[-1] if self.steps.as_list else None
        earlier = earlier_values(self.version, ArcadeBonusRepo, "effect", arcade_rotations())
        for index, (key, one) in enumerate(self.bonuses.items()):
            spent = self.costs.get(str(index))
            if spent is None:
                self.version.problem(f"ArcadeBonusCostRepo has no cost for bonus {index}")
                return
            effect = str(one.effect)
            said, unit = leading_mark(effect)
            at_gold = one.scaling.at(gold) if one.scaling else None
            self.add(str(index + 1), ArcadeShopBonus(
                order=index + 1, effect=effect, bonus=said, unit=unit, curve=LevelCurve.of(one.scaling),
                max_level=gold, top_level=top.level if top else gold, max_bonus=at_gold,
                top_bonus=at_gold * top.with_companions if top and at_gold is not None else at_gold,
                cost_to_max=spent.cost_to_max, cost_to_max_reduced=spent.cost_to_max_reduced,
                cost_rule=cost, history=[ArcadeRewording.of(one) for one in earlier.get(key, [])],
            ))


class ArcadeBucketView(View[ArcadeBucket]):
    """Each bucket's rewards, keyed by tier, in the order its code draws them, each with what it
    hands out (`ArcadeGrantFacts`): its items, each with its share where the code picks one of
    several, and the other kinds of grant."""

    place = Place("Arcade")

    draws: ArcadeReward
    grants: ArcadeGrantFacts

    def build(self) -> None:
        tiers: dict[int, list[ArcadeBucketReward]] = {}
        names: dict[int, str | None] = {}
        for one in self.draws.as_list:
            tiers.setdefault(one.tier, []).append(self._reward(one.reward, one.amount, one.chance, one.listed))
            names[one.tier] = one.bucket
        for tier, rewards in sorted(tiers.items()):
            self.add(str(tier), ArcadeBucket(tier=tier, name=names[tier], rewards=rewards))

    def _reward(self, reward: str, amount: str | None, chance: float, listed: float | None) -> ArcadeBucketReward:
        drawn = ArcadeBucketReward(id=reward, picture=picture_number(reward), amount=amount, chance=chance,
                                   listed=listed, panel_agrees=panel_agrees(chance, listed))
        grant = self.grants.get(reward)
        if grant is None:
            return drawn
        shares = [ArcadeGrantShare(item=ItemId(one.item), count=one.qty, share=share)
                  for one, share in zip(grant.items, grant.shares(chance), strict=True)]
        return drawn.model_copy(update={
            "items": shares, "slots": grant.slots, "currencies": grant.currencies, "gems": grant.gems,
            "money": grant.money, "placed": grant.placed, "portal": grant.portal,
        })


class ArcadeOddsView(View[ArcadeOddsTotal]):
    """Each reward's expected count per ball launched (`ArcadeOddsRepo`), totalled over its
    items, the likeliest first; a reward that hands out one of several keeps each item's own."""

    place = Place("Arcade")

    odds: ArcadeOddsRepo

    def build(self) -> None:
        totals: dict[str, float] = {}
        items: dict[str, list[ArcadeOddsItem]] = {}
        for one in self.odds.as_list:
            totals[one.reward] = totals.get(one.reward, 0.0) + one.per_launch
            if one.item:
                items.setdefault(one.reward, []).append(ArcadeOddsItem(item=ItemId(one.item), per_launch=one.per_launch))
        for reward, total in sorted(totals.items(), key=lambda pair: -pair[1]):
            self.add(reward, ArcadeOddsTotal(id=reward, picture=picture_number(reward), per_launch=total,
                                             items=items.get(reward, [])))


class ArcadeBeyondView(View[ArcadeBeyondStep]):
    """`ArcadeLevelStepRepo`'s levels joined with ``arcade_currencies.toml``: each counter's item,
    or its name where no item holds it. **A counter the file does not name, or names an item the
    build lacks, is a problem**, which holds the page."""

    place = Place("Arcade")

    steps: ArcadeLevelStepRepo
    item_list: ItemRepo

    def build(self) -> None:
        named = {one.counter: one for one in arcade_currencies()}
        for step in self.steps.as_list:
            entry = named.get(step.currency)
            if entry is None:
                self.version.problem(f"arcade_currencies names no counter {step.currency}")
                return
            if isinstance(entry, ArcadeCurrencyItem) and self.item_list.get(entry.item) is None:
                self.version.problem(f"arcade_currencies: counter {step.currency} names {entry.item}, not in this build")
                return
            self.add(str(step.level), ArcadeBeyondStep(
                level=step.level, price=step.price, multiplier=step.multiplier,
                item=entry.item if isinstance(entry, ArcadeCurrencyItem) else None,
                name=None if isinstance(entry, ArcadeCurrencyItem) else entry.name,
            ))
