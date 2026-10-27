"""``Module:Arcade/data.json``: the arcade's gold ball shop, its buckets, the odds per ball and the
levels past the gold balls.

Each table is a View of the page (``repos/world_2/arcade/arcade_page_views.py``,
``arcade_beyond_view.py``) published through its row model below. The rows add only what is the
page's own: a bonus's cost as a calculator formula, its earlier wordings, a bucket panel's note.
"""

from __future__ import annotations

from functools import cache
from typing import Self

from idleonwikibot import paths
from idleonwikibot.core.store.labels import release_order
from idleonwikibot.core.wiki import changelog_store
from idleonwikibot.core.wiki.effect_notes import panel_note
from idleonwikibot.core.wiki.row import Row
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import FactMissing, Subject, Table
from idleonwikibot.facts.world7.table_rules import ARCADE_COST
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.text_marks import Unit, leading_mark
from idleonwikibot.models._core.types import Chance, GameText, ItemId
from idleonwikibot.models.world_2.arcade.arcade_beyond_step import ArcadeBeyondStep
from idleonwikibot.models.world_2.arcade.arcade_bucket import (
    ArcadeBucket,
    ArcadeBucketReward,
)
from idleonwikibot.models.world_2.arcade.arcade_shop_bonus import ArcadeShopBonus
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.rules.cost_rule_repo import CostRuleRepo
from idleonwikibot.repos.world_2.arcade.arcade_beyond_view import ArcadeBeyondView
from idleonwikibot.repos.world_2.arcade.arcade_bonus_cost_repo import (
    LEVEL,
    NO_STAMP,
    RULE,
    STAMP,
)
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.world_2.arcade.arcade_overrides import arcade_rotations
from idleonwikibot.repos.world_2.arcade.arcade_page_views import (
    ArcadeBucketView,
    ArcadeOddsView,
    ArcadeShopBonusView,
)


class ArcadeBonusVersion(Row):
    """A bonus as an earlier build worded it, through the last rotation that showed it: the
    fields that differ from the wording after it."""

    through: int
    bonus: str | None = None
    effect: str | None = None
    unit: Unit | None = None
    curve: LevelCurve | None = None


class ArcadeBonusRow(Row):
    """A bonus the gold ball shop sells (`ArcadeShopBonus` says what each field is).

    ``costFormula`` is what the next level costs at level ``L``, in the calculator gadget's
    language, over the gold ball levels; the Gold Ball Stamp reads a save and is left out of
    it, and ``costToMaxReduced`` is the total with the stamp past its floor. ``curve`` is the
    bonus at a level as ``Module:PerLevel`` fills it, ``history`` its earlier wordings.
    """

    order: int
    bonus: str
    effect: str
    unit: Unit
    max_bonus: float | None
    max_level: int
    top_level: int
    top_bonus: float | None
    cost_to_max: float
    cost_to_max_reduced: float
    cost_formula: str
    curve: LevelCurve | None
    history: list[ArcadeBonusVersion] = []

    @classmethod
    def of(cls, one: ArcadeShopBonus, source: Source) -> Self:  # type: ignore[override]
        return cls(
            order=one.order, bonus=one.bonus, effect=one.effect, unit=one.unit, max_bonus=one.max_bonus,
            max_level=one.max_level, top_level=one.top_level, top_bonus=one.top_bonus,
            cost_to_max=one.cost_to_max, cost_to_max_reduced=one.cost_to_max_reduced,
            cost_formula=arcade_cost(source, one.order - 1).formula, curve=one.curve,
            history=_earlier_wordings(source.version).get(one.order, []),
        )


class ArcadeGrantItemRow(Row):
    """An item a reward hands out, with its share of the reward where it is one of several."""

    item: ItemId
    count: int
    share: Chance


class ArcadeRewardRow(Row):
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
    def of(cls, one: ArcadeBucketReward, source: Source) -> Self:  # type: ignore[override]
        drawn = cls.model_validate(one, from_attributes=True)
        return drawn if one.panel_agrees else drawn.model_copy(update={"panel_note": panel_note(one.chance, one.listed)})


class ArcadeBucketRow(Row):
    """A bucket's rewards, in the order its code draws them."""

    tier: int
    name: str | None
    rewards: list[ArcadeRewardRow]

    @classmethod
    def of(cls, one: ArcadeBucket, source: Source) -> Self:  # type: ignore[override]
        return cls(tier=one.tier, name=one.name, rewards=[ArcadeRewardRow.of(reward, source) for reward in one.rewards])


class ArcadeOddsItemRow(Row):
    """One item of a reward that hands out one of several, at its own expected count."""

    item: ItemId
    per_launch: float


class ArcadeOddsRow(Row):
    """A reward's expected count per ball launched."""

    id: str
    picture: int
    per_launch: float
    items: list[ArcadeOddsItemRow] = []


class ArcadeBeyondRow(Row):
    """A level past the gold balls: its price, its currency and the bonus's multiplier there."""

    level: int
    price: float
    currency: ItemId | str
    multiplier: float

    @classmethod
    def of(cls, one: ArcadeBeyondStep, source: Source) -> Self:  # type: ignore[override]
        return cls(level=one.level, price=one.price, multiplier=one.multiplier,
                   currency=ItemId(one.item) if one.item else str(one.name))


#: ``ArcadeCost``, read with a bonus's level as ``L``.
ARCADE_COST_READ = CostRead(ARCADE_COST, RULE, LEVEL)


def arcade_cost(source: Source, at: int) -> RuleCost:
    """What raising bonus ``at`` costs by level, from the game's ``ArcadeCost``, with no stamp.

    The formula prices the gold ball levels; each level the rule prices on its own
    (``100 == ArcadeUpg[t]``) is a flat step in another currency, drawn in the ``beyond`` table.
    """
    return ARCADE_COST_READ.cost(source.repo(CostRuleRepo).rule(ARCADE_COST, RULE), [at], {STAMP: NO_STAMP})


@cache
def _earlier_wordings(version: Version) -> dict[int, list[ArcadeBonusVersion]]:
    """Each bonus's earlier wordings, by its order, from the stored change of each build that
    rewords the shop (``arcade_rotations``) the current build has reached: what the bonus said
    before, through the rotation before the one the build first shows, so
    ``{{ArcadeShop|ids=N|rotation=R}}`` draws the version held at R."""
    order = {key: at + 1 for at, (key, _row) in enumerate(Source.for_version(version).repo(ArcadeBonusRepo).items())}
    here = release_order(version.version)
    root = changelog_store.root_of(paths.EXPORTED_ROOT)
    kept: dict[int, list[ArcadeBonusVersion]] = {}
    for rotation in arcade_rotations():
        if release_order(rotation.build) > here:
            continue
        stored = changelog_store.load(root, rotation.before, rotation.build)
        if stored is None:
            raise FactMissing(f"no stored change from {rotation.before} to {rotation.build}: "
                              "run wiki-changes --backfill")
        for repo in stored.diff.repos:
            if repo.name != ArcadeBonusRepo.__name__:
                continue
            for change in repo.changed:
                worded = {one.field: (one.before, one.after) for one in change.fields}
                if "effect" in worded and change.key in order:
                    kept.setdefault(order[change.key], []).append(
                        _reworded(rotation.first_rotation - 1, *worded["effect"]))
    return kept


def _reworded(through: int, before: str, after: str) -> ArcadeBonusVersion:
    """A bonus's wording before a build changed it: its whole sentence, and what it does and its
    unit where those changed."""
    effect = str(GameText(before))
    old, new = leading_mark(effect), leading_mark(str(GameText(after)))
    return ArcadeBonusVersion(
        through=through, effect=effect,
        bonus=old.said if old.said != new.said else None, unit=old.unit if old.unit != new.unit else None,
    )


class Arcade(Subject):
    """``Module:Arcade/data.json``'s tables, data only: ``Module:Arcade`` draws them itself."""

    place = Place("Arcade")

    bonuses = Table(ArcadeShopBonusView, row=ArcadeBonusRow, key="order", notes=False)
    buckets = Table(ArcadeBucketView, row=ArcadeBucketRow, key="tier", notes=False)
    odds = Table(ArcadeOddsView, row=ArcadeOddsRow, key="id", notes=False)
    beyond = Table(ArcadeBeyondView, row=ArcadeBeyondRow, key="level", notes=False)
