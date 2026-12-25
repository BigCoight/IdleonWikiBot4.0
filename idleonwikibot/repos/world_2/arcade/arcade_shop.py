"""The gold ball shop: each bonus as the shop shows it, with ``ArcadeCost`` by level, the gold balls it costs
to max (without the Gold Ball Stamp, and with it past the floor the rule holds it at), and ``ArcadeBonus`` at
its last gold ball level and at each level past it, without and with the companion the rule doubles it for, and
with the companion that raises the Omega level's multiplier where the build has one."""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_bonus_rule import (
    ARCADE_BONUS,
    COMPANION,
    OMEGA_COMPANION,
)
from idleonwikibot.facts.world_2.arcade.arcade_cost_rule import ARCADE_COST
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.text_marks import leading_mark
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_2.arcade.arcade_shop_bonus import (
    ArcadeRewording,
    ArcadeShopBonus,
    ArcadeShopStep,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.field_history import FieldHistory
from idleonwikibot.repos._core.grouped import Grouped, GroupedRepo
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.world_2.arcade.arcade_levels import OWNED, ArcadeLevelStepRepo

#: The Gold Ball Stamp's bonus past the floor ``ArcadeCost`` holds its discount at.
FULL_STAMP = bot_parameter(100, why="a page input the bot sets: the stamp's bonus past the rule's floor")


class ArcadeEffectHistory(FieldHistory):
    """Each earlier wording of an Arcade bonus, by the build that reworded it."""

    place = Place("Arcade")
    of = ArcadeBonusRepo
    field = "effect"


class ArcadeShopBonusRepo(Repository[ArcadeShopBonus]):
    """Each bonus of the gold ball shop, keyed by its row in ``ArcadeShopInfo``.

    The last gold ball level is the level under the first one past the gold balls
    (`ArcadeLevelStepRepo`): the first level ``ArcadeCost`` prices on its own. **A build whose
    steps are missing is a problem**, which holds the page.
    """

    place = Place("Arcade")

    bonuses: ArcadeBonusRepo
    steps: ArcadeLevelStepRepo
    earlier: ArcadeEffectHistory

    def build(self) -> None:
        steps = self.steps.as_list
        if not steps:
            self.version.problem("ArcadeLevelStepRepo holds no level past the gold balls")
            return
        gold, top = steps[0].level - 1, steps[-1]
        for index, (key, one) in enumerate(self.bonuses.items()):
            effect = str(one.effect)
            said, unit = leading_mark(effect)
            self.add(str(index), ArcadeShopBonus(
                index=index, order=index + 1, effect=effect, bonus=said, unit=unit, curve=LevelCurve.of(one.scaling),
                max_level=gold, top_level=top.level,
                history=[ArcadeRewording.of(held) for held in self.earlier.as_list if held.key == key],
            ))


#: The gold balls a bonus costs from level 0 to its last gold ball level, without the stamp and with it.
COST_TO_MAX = Rule(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, field="max_level", args=("index",), mode=Mode.SUMMED)
COST_TO_MAX_REDUCED = Rule(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, field="max_level", args=("index",),
                             page={"stamp": FULL_STAMP}, mode=Mode.SUMMED)


class ArcadeShopStepLevelRepo(Repository[ArcadeShopStep]):
    """Each bonus at each level past its gold balls, keyed ``index:level``, in the shop's order."""

    place = Place("Arcade")

    bonuses: ArcadeShopBonusRepo
    steps: ArcadeLevelStepRepo

    def build(self) -> None:
        for one in self.bonuses.as_list:
            for step in self.steps.as_list:
                self.add(f"{one.index}:{step.level}", ArcadeShopStep(index=one.index, level=step.level))


class ArcadeShopStepRepoRow(ArcadeShopStep):
    """A bonus at a level past its gold balls: ``ArcadeBonus`` there, without and with the companion owned, and
    with the Omega level's companion owned, alone and with the first; None where the build has no such companion."""

    value: Numeric | None = None
    with_companion: Numeric | None = None
    with_omega_companion: Numeric | None = None
    with_both: Numeric | None = None


class ArcadeShopStepRepo(Combined[ArcadeShopStepRepoRow]):
    """`ArcadeShopStepLevelRepo`'s rows with ``ArcadeBonus`` at the row's level, without and with the companion."""

    primary = ArcadeShopStepLevelRepo
    place = Place("Arcade", plumbing=True)
    joins = (
        Join(Rule(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopStepLevelRepo, field="level", args=("index",), mode=Mode.AT),
             drop=("level",), rename={"value": "value"}),
        Join(Rule(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopStepLevelRepo, field="level", args=("index",),
                  page={COMPANION: OWNED}, mode=Mode.AT), drop=("level",), rename={"value": "with_companion"}),
        Join(Rule(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopStepLevelRepo, field="level", args=("index",),
                  page={OMEGA_COMPANION: OWNED}, mode=Mode.AT), drop=("level",), rename={"value": "with_omega_companion"}),
        Join(Rule(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopStepLevelRepo, field="level", args=("index",),
                  page={COMPANION: OWNED, OMEGA_COMPANION: OWNED}, mode=Mode.AT),
             drop=("level",), rename={"value": "with_both"}),
    )


class ArcadeShopSteps(Model):
    """A bonus's values at each level past its gold balls."""

    index: int
    steps: list[ArcadeShopStepRepoRow]

    class Meta:
        hide = ("index",)


class ArcadeShopStepsRepo(GroupedRepo[ArcadeShopSteps]):
    """`ArcadeShopStepRepo`'s rows grouped by bonus, keyed by its row in ``ArcadeShopInfo``."""

    place = Place("Arcade")
    grouped = Grouped(ArcadeShopStepRepo, by="index", into="steps")


class ArcadeShopRow(ArcadeShopBonus):
    """A bonus with its price by level (``ArcadeCost``), its gold balls to max without the Gold Ball
    Stamp and with it, and the bonus (``ArcadeBonus``) at its last gold ball level without and with the
    companion, at each level past it (``steps``), and at the shop's top with the companion; with both companions
    it is the last step's ``with_both``."""

    cost: RulePrice | None = None
    cost_to_max: Numeric | None = None
    cost_to_max_reduced: Numeric | None = None
    max_bonus: Numeric | None = None
    max_bonus_owned: Numeric | None = None
    top_bonus: Numeric | None = None
    steps: list[ArcadeShopStepRepoRow] | None = None


class ArcadeShop(Combined[ArcadeShopRow]):
    """`ArcadeShopBonusRepo`'s bonuses with ``ArcadeCost`` by level, the gold balls to max, and the bonus at its
    last gold ball level without and with the companion owned, at each level past it, and at the shop's top
    with the companion owned."""

    primary = ArcadeShopBonusRepo
    joins = (
        Join(Rule(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, args=("index",), mode=Mode.PRICED), into="cost"),
        Join(COST_TO_MAX, rename={"total": "cost_to_max"}),
        Join(COST_TO_MAX_REDUCED, rename={"total": "cost_to_max_reduced"}),
        Join(Rule(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopBonusRepo, field="max_level", args=("index",), mode=Mode.AT), drop=("level",),
             rename={"value": "max_bonus"}),
        Join(Rule(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopBonusRepo, field="max_level", args=("index",),
                  page={COMPANION: OWNED}, mode=Mode.AT), drop=("level",), rename={"value": "max_bonus_owned"}),
        Join(Rule(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopBonusRepo, field="top_level", args=("index",),
                page={COMPANION: OWNED}, mode=Mode.AT), drop=("level",), rename={"value": "top_bonus"}),
        Join(ArcadeShopStepsRepo, drop=("index",)),
    )
