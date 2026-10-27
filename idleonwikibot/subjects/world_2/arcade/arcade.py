"""``Module:Arcade/data.json``: the arcade's gold ball shop, its buckets, the odds per ball and the
levels past the gold balls.

Each table is a View of the page (``repos/world_2/arcade/arcade_page_views.py``) published through
its row model below. The rows add only what is the page's own: a bonus's cost as a calculator
formula, its earlier wordings, a bucket panel's note.
"""

from __future__ import annotations

from typing import Self

from pydantic import BaseModel

from idleonwikibot.core.wiki.effect_notes import panel_note
from idleonwikibot.core.wiki.row import Row
from idleonwikibot.core.wiki.rule_formula import CostRead, rule_cost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world7.table_rules import ARCADE_COST
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.earlier_value import EarlierValue
from idleonwikibot.models._core.text_marks import Unit, leading_mark
from idleonwikibot.models._core.types import Amount, Chance, GameText, ItemId
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_bonus_cost_repo import (
    LEVEL,
    NO_STAMP,
    RULE,
    STAMP,
)
from idleonwikibot.repos.world_2.arcade.arcade_page_views import (
    ArcadeBeyondStep,
    ArcadeBeyondView,
    ArcadeBucket,
    ArcadeBucketReward,
    ArcadeBucketView,
    ArcadeOddsView,
    ArcadeShopBonus,
    ArcadeShopBonusView,
)

#: ``ArcadeCost``, read with a bonus's level as ``L``: the rule the shop's prices are written from.
ARCADE_COST_READ = CostRead(ARCADE_COST, RULE, LEVEL)


class ArcadeBonusVersion(Row[BaseModel]):
    """A bonus as an earlier build worded it, through the last rotation that showed it: its whole
    sentence, and what it does and its unit where those changed."""

    through: int
    bonus: str | None = None
    effect: str | None = None
    unit: Unit | None = None
    curve: LevelCurve | None = None

    @classmethod
    def reworded(cls, earlier: EarlierValue) -> Self:
        effect = str(GameText(str(earlier.before)))
        old, new = leading_mark(effect), leading_mark(str(GameText(str(earlier.after))))
        return cls(through=earlier.through, effect=effect, bonus=old.said if old.said != new.said else None,
                   unit=old.unit if old.unit != new.unit else None)


class ArcadeBonusRow(Row[ArcadeShopBonus]):
    """A bonus the gold ball shop sells (`ArcadeShopBonus` says what each field is).

    ``costFormula`` is what the next level costs at level ``L``, in the calculator gadget's
    language, over the gold ball levels, written from the View's ``ArcadeCost``; the Gold Ball
    Stamp reads a save and is left out of it. ``curve`` is the bonus at a level as
    ``Module:PerLevel`` fills it, ``history`` its earlier wordings.
    """

    order: int
    bonus: str
    effect: str
    unit: Unit
    max_bonus: Amount | None
    max_level: int
    top_level: int
    top_bonus: Amount | None
    cost_to_max: Amount
    cost_to_max_reduced: Amount
    cost_formula: str = ""
    curve: LevelCurve | None
    history: list[ArcadeBonusVersion] = []

    @classmethod
    def of(cls, one: ArcadeShopBonus, source: Source) -> Self:
        formula = rule_cost(one.cost_rule, [one.order - 1], ARCADE_COST_READ.level, {STAMP: NO_STAMP}).formula
        return cls.model_validate(one, from_attributes=True).model_copy(update={
            "cost_formula": formula, "history": [ArcadeBonusVersion.reworded(earlier) for earlier in one.earlier]})


class ArcadeGrantItemRow(Row[BaseModel]):
    """An item a reward hands out, with its share of the reward where it is one of several."""

    item: ItemId
    count: int
    share: Chance


class ArcadeRewardRow(Row[ArcadeBucketReward]):
    """A reward a bucket draws, what it hands out, and a note where the bucket's panel shows
    another chance or none."""

    id: str
    picture: int
    amount: str | None
    chance: Chance
    items: list[ArcadeGrantItemRow] = []
    slots: list[int] = []
    currencies: list[str] = []
    gems: bool = False
    money: bool = False
    placed: str | None = None
    portal: str | None = None
    panel_note: str | None = None

    @classmethod
    def of(cls, one: ArcadeBucketReward, source: Source) -> Self:
        drawn = cls.model_validate(one, from_attributes=True)
        return drawn if one.panel_agrees else drawn.model_copy(update={"panel_note": panel_note(one.chance, one.listed)})


class ArcadeBucketRow(Row[ArcadeBucket]):
    """A bucket's rewards, in the order its code draws them."""

    tier: int
    name: str | None
    rewards: list[ArcadeRewardRow]

    @classmethod
    def of(cls, one: ArcadeBucket, source: Source) -> Self:
        return cls(tier=one.tier, name=one.name, rewards=[ArcadeRewardRow.of(reward, source) for reward in one.rewards])


class ArcadeOddsItemRow(Row[BaseModel]):
    """One item of a reward that hands out one of several, at its own expected count."""

    item: ItemId
    per_launch: float


class ArcadeOddsRow(Row[BaseModel]):
    """A reward's expected count per ball launched."""

    id: str
    picture: int
    per_launch: float
    items: list[ArcadeOddsItemRow] = []


class ArcadeBeyondRow(Row[ArcadeBeyondStep]):
    """A level past the gold balls: its price, its currency and the bonus's multiplier there."""

    level: int
    price: Amount
    currency: ItemId | str
    multiplier: float

    @classmethod
    def of(cls, one: ArcadeBeyondStep, source: Source) -> Self:
        return cls(level=one.level, price=one.price, multiplier=one.multiplier,
                   currency=ItemId(one.item) if one.item else str(one.name))


class Arcade(Subject):
    """``Module:Arcade/data.json``'s tables, data only: ``Module:Arcade`` draws them itself."""

    place = Place("Arcade")

    bonuses = Table(ArcadeShopBonusView, row=ArcadeBonusRow, key="order", notes=False)
    buckets = Table(ArcadeBucketView, row=ArcadeBucketRow, key="tier", notes=False)
    odds = Table(ArcadeOddsView, row=ArcadeOddsRow, key="id", notes=False)
    beyond = Table(ArcadeBeyondView, row=ArcadeBeyondRow, key="level", notes=False)
