"""``Module:Arcade/data.json``: the arcade's gold ball shop and its buckets.

The buckets are `ArcadeBucketDrawRepo`'s rewards per tier, each at the chance
the bucket's code draws it (``panelNote`` where the bucket's panel says
otherwise or omits it), named from ``arcade_buckets.toml``, with what each
hands out from `ArcadeGrantFacts`: its items, each with its share of the
reward where the code picks one of several, or the kind of grant (portal,
account slot, currency, gems, money, a picture placed on the board).

The odds (`ArcadeOddsRepo`) are each reward's expected count per ball
launched, the balls its portals and the jackpot drop included, from the ball's
own motion; a reward that hands out one of several items keeps them, each with
its own figure.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.store.labels import release_order
from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.effect_notes import panel_note
from idleonwikibot.core.wiki.row import Row
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.facts.world7.table_rules import ARCADE_BONUS, ARCADE_COST
from idleonwikibot.models.world_2.arcade.arcade_bonus import (
    ArcadeBonus as ArcadeBonusModel,
)
from idleonwikibot.models.world_2.arcade.arcade_level_step import ArcadeLevelStep
from idleonwikibot.models.world_2.arcade.arcade_reward import picture_number
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.rules.cost_rule_repo import CostRuleRepo
from idleonwikibot.repos.world_2.arcade.arcade_beyond_view import ArcadeBeyondView
from idleonwikibot.repos.world_2.arcade.arcade_bonus import ArcadeBonus
from idleonwikibot.repos.world_2.arcade.arcade_bonus_cost_repo import (
    FULL_STAMP,
    LEVEL,
    NO_STAMP,
    RULE,
    STAMP,
)
from idleonwikibot.repos.world_2.arcade.arcade_bucket_draw_repo import (
    panel_rounds_to,
)
from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFacts
from idleonwikibot.repos.world_2.arcade.arcade_level_step_repo import ArcadeLevelStepRepo
from idleonwikibot.repos.world_2.arcade.arcade_odds_repo import ArcadeOddsRepo
from idleonwikibot.repos.world_2.arcade.arcade_reward import ArcadeReward
from idleonwikibot.subjects.world_2.arcade.rows import (
    VERSIONED,
    ArcadeBeyondRow,
    ArcadeBonusRow,
    ArcadeBonusVersion,
    ArcadeBucketRow,
    ArcadeGrantItemRow,
    ArcadeOddsItemRow,
    ArcadeOddsRow,
    ArcadeRewardRow,
)

#: ``ArcadeCost``, read with a bonus's level as ``L``.
ARCADE_COST_READ = CostRead(ARCADE_COST, RULE, LEVEL)

#: The Gold Ball Stamp's bonus as the rule reads it: none, and past the floor
#: the rule holds its discount at.
_NO_STAMP, _FULL_STAMP = {STAMP: NO_STAMP}, {STAMP: FULL_STAMP}


def _arcade_cost(source: Source, at: int, stamp: dict[str, int]) -> RuleCost:
    """What raising bonus ``at`` costs by level, from the game's ``ArcadeCost``.

    The formula prices the gold ball levels; each level the rule prices on its
    own (``100 == ArcadeUpg[t]``) is a flat step in another currency, drawn in
    the shared ``beyond`` table. Rounded with ``jsround``, the game's
    ``Math.round``.
    """
    return ARCADE_COST_READ.cost(source.repo(CostRuleRepo).rule(ARCADE_COST, RULE), [at], stamp)


def _gold_levels(cost: RuleCost) -> int:
    """The levels paid in gold balls: up to the first flat step.

    **Levels 0 to 99, not 1 to 100**: the cost of the next level is worked out
    from the level you are on, so the hundredth is bought at level 99. Totalled
    over levels 1 to 100, every figure is one step high (33,155 for a standard
    bonus where the game charges 32,457).
    """
    return needs(cost.first_step, "a level ArcadeCost prices on its own")


#: A bonus's text: the mark the running game fills with the bonus's value, then
#: its unit, then what it does. ``+{`` is a plain amount, ``+{%`` a percentage and
#: ``}x`` a multiplier (``1 + value / 100``), which the shop shows since 1.23.
_BONUS_TEXT = re.compile(r"^\+?(?P<mark>[{}])(?P<unit>[%x])?\s*(?P<name>\S.*)$")


def _bonus_text(effect: str) -> tuple[str, str]:
    """What a bonus does and its unit (``flat``, ``percent`` or ``multiplier``) from the game's text.

    Raises:
        ValueError: The text has a form the shop has not shown before, which
            would otherwise reach a page with its mark unfilled.
    """
    found = _BONUS_TEXT.match(effect)
    mark, unit = (found["mark"], found["unit"]) if found else (None, None)
    if found is None or (mark == "}") != (unit == "x") or unit not in (None, "%", "x"):
        raise ValueError(f"an arcade bonus text this reader does not know: {effect!r}")
    return found["name"].strip(), "multiplier" if unit == "x" else "percent" if unit == "%" else "flat"


def _history(source: Source, rows: list[ArcadeBonusRow]) -> list[ArcadeBonusRow]:
    """Each bonus with its ``history``: its earlier versions and the last rotation each showed.

    ``overrides/wiki/arcade_rotations.toml`` names the first rotation each
    build shows. For every such build the current build has reached, the
    bonuses whose wording or curve differ from the build before it keep that
    build's version with ``through``, the last rotation that showed it, so
    ``{{ArcadeShop|ids=N|rotation=R}}`` draws the version held at R.

    Raises:
        ValueError: An entry has no evidence, names no build before it, or
            names builds the sections do not hold.
    """
    entries = sorted(load("arcade_rotations").get("build", []), key=lambda one: release_order(str(one["build"])))
    here = release_order(source.version.version)
    kept: dict[int, list[ArcadeBonusVersion]] = {}
    for entry in entries:
        if not str(entry.get("why", "")).strip():
            raise ValueError(f"arcade_rotations: {entry['build']}: no evidence for its first rotation")
        if release_order(str(entry["build"])) > here:
            continue
        after = shop_rows(Source.for_version(source.version.sibling(str(entry["build"]))))
        before = shop_rows(Source.for_version(source.version.sibling(str(entry["before"]))))
        through = int(entry["first_rotation"]) - 1
        for old, new in zip(before, after, strict=False):
            changed = {name: getattr(old, name) for name in VERSIONED if getattr(old, name) != getattr(new, name)}
            if changed:
                kept.setdefault(old.order, []).append(ArcadeBonusVersion(through=through, **changed))
    return [row.model_copy(update={"history": kept[row.order]}) if row.order in kept else row for row in rows]


def _shop_row(source: Source, at: int, one: ArcadeBonusModel, top: ArcadeLevelStep | None) -> ArcadeBonusRow:
    """Bonus ``at`` of the shop, without its history."""
    effect = str(one.effect)
    said, unit = _bonus_text(effect)
    curve = one.scaling
    cost = _arcade_cost(source, at, _NO_STAMP)
    gold = _gold_levels(cost)
    at_gold = curve.at(gold) if curve else None
    return ArcadeBonusRow(
        order=at + 1, bonus=said, effect=effect, unit=unit, is_percent=1 if unit == "percent" else 0,
        max_bonus=at_gold, max_level=gold, top_level=top.level if top else gold,
        top_bonus=None if at_gold is None else at_gold * top.with_companions if top else at_gold,
        cost_to_max=int(cost.total(0, gold)), cost_formula=cost.formula,
        func=str(curve.func) if curve else "", x1=curve.x1 if curve else None, x2=curve.x2 if curve else None,
        curve=fitted_curve(one.own_curve()),
    )


def shop_rows(source: Source) -> list[ArcadeBonusRow]:
    steps = source.repo(ArcadeLevelStepRepo).as_list
    top = steps[-1] if steps else None
    return [_shop_row(source, at, one, top) for at, one in enumerate(source.repo(ArcadeBonus).as_list)]


def arcadeshop_rows(source: Source) -> list[ArcadeBonusRow]:
    """Every bonus the arcade's gold ball shop sells.

    ``order`` counts from 1, which is what the wiki numbers its pictures by:
    ``Gold Ball Shop 28.png`` is the 28th, and the game's own row 27.

    ``bonus`` is what the bonus does, with the game's mark and its unit taken
    off -- the mark is where the running game writes your current total.
    ``effect`` is the game's whole sentence, its mark left for the module to
    fill from ``curve`` as every other subject's text is. ``unit`` says what the
    mark stood for: an amount, a percentage or a multiplier (``}x``, shown as
    ``1 + value / 100``), and ``isPercent`` whether it stood in front of a
    ``%``, because a page printing *15* where the game means *15%* has
    published a wrong number. ``maxBonus`` is the curve at ``maxLevel``, the
    last level paid in gold balls; ``topLevel`` is the shop's top, past the
    flat steps (:func:`arcade_beyond`), and ``topBonus`` the most the bonus
    reaches: its curve at ``maxLevel`` times what ``ArcadeBonus`` multiplies it
    by at the top, with every companion the rule reads owned. The levels past
    the gold balls multiply the bonus and do not raise its curve.
    ``history`` holds the versions an earlier build showed (:func:`_history`).

    ``costFormula`` is what the next level costs at level ``L``, in the
    calculator gadget's language, over the gold ball levels, and ``costToMax``
    is it summed over them. The Gold Ball Stamp discounts it by up to 40%,
    which reads a save and is left out.

    ``curve`` is the bonus at a level as ``Module:PerLevel`` fills it (none for
    a kind it has no curve for). The curve is published beside the value it
    produces, so a page wanting the bonus at some other level has what it
    needs and cannot disagree with this one.
    """
    needs(source.repo(CostRuleRepo).rule(ARCADE_BONUS, "ArcadeBonus"), "the arcade_bonus_rule code fact")
    return _history(source, shop_rows(source))


def _grant(source: Source, reward_id: str, chance: float) -> dict[str, Any]:
    """What reward ``reward_id`` hands out, as the fields of its row it fills."""
    grant = source.repo(ArcadeGrantFacts).by_key.get(reward_id)
    if grant is None:
        return {}
    items = [ArcadeGrantItemRow(item=source.item_name(one.item), count=one.qty, share=share)
             for one, share in zip(grant.items, grant.shares(chance), strict=True)]
    given = grant.model_dump(include={"slots", "currencies", "gems", "money", "placed", "portal"})
    return ({"items": items} if items else {}) | {kind: value for kind, value in given.items() if value}


def arcade_buckets(source: Source) -> list[ArcadeBucketRow]:
    """Each bucket's rewards, in the order its code draws them."""
    tiers: dict[int, list[ArcadeRewardRow]] = {}
    names: dict[int, str | None] = {}
    for one in source.repo(ArcadeReward).as_list:
        listed = None if one.listed is None else float(one.listed)
        filled = _grant(source, one.reward, one.chance)
        if listed is None or not panel_rounds_to(one.chance, listed, f"{listed * 100:g}"):
            filled["panel_note"] = panel_note(one.chance, listed)
        tiers.setdefault(one.tier, []).append(ArcadeRewardRow(
            id=one.reward, picture=picture_number(one.reward), amount=one.amount, chance=one.chance, **filled))
        names[one.tier] = one.bucket
    return [ArcadeBucketRow(tier=tier, name=names[tier], rewards=rewards) for tier, rewards in sorted(tiers.items())]


def arcade_odds(source: Source) -> list[ArcadeOddsRow]:
    """Each reward's expected count per ball launched, the likeliest first."""
    totals: dict[str, float] = {}
    items: dict[str, list[ArcadeOddsItemRow]] = {}
    for one in source.repo(ArcadeOddsRepo).as_list:
        totals[one.reward] = totals.get(one.reward, 0.0) + one.per_launch
        if one.item:
            items.setdefault(one.reward, []).append(
                ArcadeOddsItemRow(item=source.item_name(one.item), per_launch=one.per_launch))
    rows = [ArcadeOddsRow(id=reward, picture=picture_number(reward), per_launch=total,
                          **({"items": items[reward]} if reward in items else {}))
            for reward, total in totals.items()]
    return sorted(rows, key=lambda row: -row.per_launch)


def arcade_beyond(source: Source) -> list[ArcadeBeyondRow]:
    """The levels past the gold balls, the same for every bonus: each level reached,
    its price and currency, and what the bonus is multiplied by there
    (`ArcadeBeyondView`): the currency's item's name, or the name the game writes."""
    return [ArcadeBeyondRow(level=step.level, price=step.price, multiplier=step.multiplier,
                            currency=source.item_name(step.item) if step.item else str(step.name))
            for step in source.repo(ArcadeBeyondView).as_list]


class Arcade(Subject):
    """``Module:Arcade/data.json``'s rows as data-only tables, and the Gold Ball Stamp's costs as
    the values of ``values``: ``Module:Arcade`` draws them itself."""

    place = Place("Arcade")

    bonuses = Table("bonus_rows", key="order", notes=False)
    buckets = Table("bucket_rows", key="tier", notes=False)
    odds = Table("odds_rows", key="id", notes=False)
    beyond = Table("beyond_rows", key="level", notes=False)
    values = Table("_no_rows", key="key", notes=False, values="_page_values")

    def bonus_rows(self) -> list[ArcadeBonusRow]:
        return arcadeshop_rows(self.source)

    def bucket_rows(self) -> list[ArcadeBucketRow]:
        return arcade_buckets(self.source)

    def odds_rows(self) -> list[ArcadeOddsRow]:
        return arcade_odds(self.source)

    def beyond_rows(self) -> list[ArcadeBeyondRow]:
        return arcade_beyond(self.source)

    def _no_rows(self) -> list[Row]:
        return []

    def _page_values(self) -> dict[str, list[int]]:
        """Each bonus's cost to max with the Gold Ball Stamp's most reduction, in the bonuses' order."""
        bonuses = len(self.source.repo(ArcadeBonus).as_list)
        costs = (_arcade_cost(self.source, at, _FULL_STAMP) for at in range(bonuses))
        return {"reducedCosts": [int(cost.total(0, _gold_levels(cost))) for cost in costs]}
