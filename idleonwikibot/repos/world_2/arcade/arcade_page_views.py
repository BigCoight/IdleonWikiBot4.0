"""The Arcade page's Views: the shop's bonuses with their rules run, the buckets grouped by tier,
the odds totalled per reward. Built for the build being sent, never exported."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import exact_levels
from idleonwikibot.facts.world7.table_rules import ARCADE_BONUS, ARCADE_COST
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.text_marks import leading_mark
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.world_2.arcade.arcade_bucket import (
    ArcadeBucket,
    ArcadeBucketReward,
    ArcadeGrantShare,
    ArcadeOddsItem,
    ArcadeOddsTotal,
)
from idleonwikibot.models.world_2.arcade.arcade_reward import picture_number
from idleonwikibot.models.world_2.arcade.arcade_shop_bonus import ArcadeShopBonus
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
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
from idleonwikibot.repos.world_2.arcade.arcade_reward import ArcadeReward


class ArcadeShopBonusView(View[ArcadeShopBonus]):
    """Each bonus of the gold ball shop, keyed by its order: its text read for its mark, its
    curve, its last gold ball level and the shop's top, and its costs (`ArcadeBonusCostRepo`).
    **A build whose rules are missing, or whose cost rule prices no level on its own, is a
    problem**, which holds the page."""

    place = Place("Arcade")

    bonuses: ArcadeBonusRepo
    costs: ArcadeBonusCostRepo
    steps: ArcadeLevelStepRepo

    def build(self) -> None:
        cost, bonus = self.rule(ARCADE_COST, RULE), self.rule(ARCADE_BONUS, "ArcadeBonus")
        if cost is None or bonus is None:
            return
        priced_alone = exact_levels(cost.expression, LEVEL)
        if not priced_alone:
            self.version.problem(f"{ARCADE_COST.name}: no level priced on its own, so no last gold ball level")
            return
        gold = min(priced_alone)
        top = self.steps.as_list[-1] if self.steps.as_list else None
        for index, one in enumerate(self.bonuses.as_list):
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
