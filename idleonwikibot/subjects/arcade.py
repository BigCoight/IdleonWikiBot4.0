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

import functools
import re
from typing import Any

from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.effect_notes import panel_note
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import FactMissing, Subject, Table, needs
from idleonwikibot.facts.world7.table_rules import ARCADE_BONUS, ARCADE_COST
from idleonwikibot.repos.arcade.arcade_bonus import ArcadeBonus
from idleonwikibot.repos.arcade.arcade_bonus_cost_repo import (
    FULL_STAMP,
    LEVEL,
    NO_STAMP,
    RULE,
    STAMP,
)
from idleonwikibot.repos.arcade.arcade_bucket_draw_repo import (
    panel_rounds_to,
)
from idleonwikibot.repos.arcade.arcade_grant_facts import ArcadeGrantFacts
from idleonwikibot.repos.arcade.arcade_level_step_repo import ArcadeLevelStepRepo
from idleonwikibot.repos.arcade.arcade_odds_repo import ArcadeOddsRepo
from idleonwikibot.repos.arcade.arcade_reward import ArcadeReward
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.cost_rule_repo import CostRuleRepo
from idleonwikibot.repos.overrides import load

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


def _arcade_curve(func: str, x1: object, x2: object) -> dict[str, Any] | None:
    """The bonus at a level as a per-level curve, the shape ``Module:PerLevel`` fills from.

    The game's ``add`` with no ``x2`` is ``x1`` a level, ``decay`` is
    ``x1 × level ÷ (x2 + level)`` and ``intervalAdd`` is ``x1 + ⌊level ÷ x2⌋``;
    every shop bonus is one of the three. Any other kind has no curve, and its
    bonus is drawn as the game's text alone.
    """
    if func == "add" and not x2:
        return {"kind": "add", "per": x1}
    if func in ("decay", "intervalAdd"):
        return {"kind": func, "x1": x1, "x2": x2}
    return None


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


def _label_key(label: str) -> tuple[int, int, str]:
    """A build's label in release order: ``1.20b`` after ``1.20a`` after ``1.20``."""
    found = re.fullmatch(r"(\d+)\.(\d+)([a-z]*)", label)
    if found is None:
        raise ValueError(f"build label {label!r} is not a version")
    return int(found[1]), int(found[2]), found[3]


#: The fields of a bonus a build can change, and so the fields history keeps.
_VERSIONED = ("bonus", "effect", "unit", "isPercent", "maxBonus", "func", "x1", "x2", "curve")


def _history(source: Source, rows: list[dict[str, Any]]) -> None:
    """Give each bonus a ``history``: its earlier versions and the last rotation each showed.

    ``overrides/wiki/arcade_rotations.toml`` names the first rotation each
    build shows. For every such build the current build has reached, the
    bonuses whose wording or curve differ from the build before it keep that
    build's version with ``through``, the last rotation that showed it, so
    ``{{ArcadeShop|ids=N|rotation=R}}`` draws the version held at R.

    Raises:
        ValueError: An entry has no evidence, names no build before it, or
            names builds the sections do not hold.
    """
    entries = sorted(load("arcade_rotations").get("build", []), key=lambda one: _label_key(str(one["build"])))
    here = _label_key(source.version.version)
    for entry in entries:
        if not str(entry.get("why", "")).strip():
            raise ValueError(f"arcade_rotations: {entry['build']}: no evidence for its first rotation")
        if _label_key(str(entry["build"])) > here:
            continue
        after = arcade_shop_rows(Source.for_version(source.version.sibling(str(entry["build"]))), history=False)
        before = arcade_shop_rows(Source.for_version(source.version.sibling(str(entry["before"]))), history=False)
        through = int(entry["first_rotation"]) - 1
        for old, new in zip(before, after, strict=False):
            if any(old[field] != new[field] for field in _VERSIONED):
                kept = {field: old[field] for field in _VERSIONED if old[field] != new[field]}
                rows[int(old["order"]) - 1].setdefault("history", []).append({"through": through, **kept})


def arcade_shop_rows(source: Source, history: bool = True) -> list[dict[str, Any]]:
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
    rows: list[dict[str, Any]] = []
    if history:
        # An earlier build read for history may predate the fact; the published one may not.
        needs(source.repo(CostRuleRepo).rule(ARCADE_BONUS, "ArcadeBonus"), "the arcade_bonus_rule code fact")
    steps = source.repo(ArcadeLevelStepRepo).as_list
    top = steps[-1] if steps else None
    for at, one in enumerate(source.repo(ArcadeBonus).as_list):
        effect = str(one.effect).replace("_", " ").strip()
        said, unit = _bonus_text(effect)
        curve = one.scaling
        cost = _arcade_cost(source, at, _NO_STAMP)
        gold = _gold_levels(cost)
        rows.append(
            {
                "order": at + 1,
                "bonus": said,
                "effect": effect,
                "unit": unit,
                "isPercent": 1 if unit == "percent" else 0,
                "maxBonus": whole(curve.at(gold)) if curve else None,
                "maxLevel": gold,
                "topLevel": int(top.level) if top else gold,
                "topBonus": (whole(curve.at(gold) * float(top.with_companions)) if top else whole(curve.at(gold)))
                if curve else None,
                "costToMax": int(cost.total(0, gold)),
                "costFormula": cost.formula,
                "func": str(curve.func) if curve else "",
                "x1": whole(curve.x1) if curve else None,
                "x2": whole(curve.x2) if curve else None,
                "curve": _arcade_curve(str(curve.func), whole(curve.x1), whole(curve.x2)) if curve else None,
            }
        )
    if history:
        _history(source, rows)
    return rows


def _grant(source: Source, reward_id: str, chance: float) -> dict[str, Any]:
    grant = source.repo(ArcadeGrantFacts).by_key.get(reward_id)
    if grant is None:
        return {}
    found: dict[str, Any] = {}
    if grant.items:
        found["items"] = [
            {"item": source.item_name(one.item), "count": one.qty, "share": share}
            for one, share in zip(grant.items, grant.shares(chance), strict=True)
        ]
    for kind in ("slots", "currencies", "gems", "money", "placed", "portal"):
        value = getattr(grant, kind)
        if value:
            found[kind] = list(value) if isinstance(value, list) else value
    return found


def arcade_buckets(source: Source) -> list[dict[str, Any]]:
    """Each bucket's rewards, in the order its code draws them."""
    tiers: dict[int, list[dict[str, Any]]] = {}
    names: dict[int, str | None] = {}
    for one in source.repo(ArcadeReward).as_list:
        chance = float(one.chance)
        listed = None if one.listed is None else float(one.listed)
        row: dict[str, Any] = {
            "id": one.reward, "picture": int(one.reward[1:]) + 1,
            "amount": one.amount, "chance": chance, **_grant(source, one.reward, chance),
        }
        if listed is None or not panel_rounds_to(chance, listed, f"{listed * 100:g}"):
            row["panelNote"] = panel_note(chance, listed)
        tiers.setdefault(int(one.tier), []).append(row)
        names[int(one.tier)] = one.bucket
    return [{"tier": tier, "name": names[tier], "rewards": rewards} for tier, rewards in sorted(tiers.items())]


def arcade_odds(source: Source) -> list[dict[str, Any]]:
    """Each reward's expected count per ball launched, the likeliest first."""
    rewards: dict[str, dict[str, Any]] = {}
    for one in source.repo(ArcadeOddsRepo).as_list:
        row = rewards.setdefault(one.reward, {"id": one.reward, "picture": int(one.reward[1:]) + 1, "perLaunch": 0.0})
        row["perLaunch"] += float(one.per_launch)
        if one.item:
            row.setdefault("items", []).append({"item": source.item_name(one.item), "perLaunch": float(one.per_launch)})
    return sorted(rewards.values(), key=lambda row: -row["perLaunch"])


def arcade_beyond(source: Source) -> list[dict[str, Any]]:
    """The levels past the gold balls, the same for every bonus: each level reached,
    its price and currency, and what the bonus is multiplied by there.

    The currency's name is read from the item its counter counts, or from
    ``overrides/names/arcade_currencies.toml`` where no item holds it, checked
    against the game's own text.

    Raises:
        FactMissing: A counter with no entry, an item the build lacks, or
            evidence text the build no longer holds.
    """
    names = {int(one["counter"]): one for one in load("arcade_currencies").get("currency", [])}
    items = source.repo(ItemRepo).by_key
    rows: list[dict[str, Any]] = []
    for step in source.repo(ArcadeLevelStepRepo).as_list:
        entry = names.get(int(step.currency))
        if entry is None:
            raise FactMissing(f"arcade_currencies names no counter {step.currency}")
        if "item" in entry:
            if entry["item"] not in items:
                raise FactMissing(f"arcade_currencies: counter {step.currency} names {entry['item']}, not in this build")
            name = source.item_name(str(entry["item"]))
        else:
            held = items.get(str(entry["evidence_item"]))
            if held is None or str(entry["evidence_text"]) not in held.model_dump_json():
                raise FactMissing(f"arcade_currencies: {entry['evidence_item']} no longer says {entry['evidence_text']!r}")
            name = str(entry["name"])
        rows.append({"level": int(step.level), "price": whole(float(step.price)), "currency": name,
                     "multiplier": whole(float(step.multiplier))})
    return rows


def _payload(source: Source, version: str) -> dict[str, Any]:
    """The gold ball shop and the buckets."""
    bonuses = arcade_shop_rows(source)
    return {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "bonuses": len(bonuses),
        },
        "bonuses": bonuses,
        "buckets": arcade_buckets(source),
        "odds": arcade_odds(source),
        "beyond": arcade_beyond(source),
        # Each bonus's cost to max with the Gold Ball Stamp's most reduction, in the bonuses' order.
        "reducedCosts": [int(cost.total(0, _gold_levels(cost)))
                         for cost in (_arcade_cost(source, at, _FULL_STAMP) for at in range(len(bonuses)))],
    }


class Arcade(Subject):
    """``Module:Arcade/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Arcade`` draws them itself."""

    bonuses = Table("_bonuses_rows", key="order", notes=False)
    buckets = Table("_buckets_rows", key="tier", notes=False)
    odds = Table("_odds_rows", key="id", notes=False)
    beyond = Table("_beyond_rows", key="level", notes=False)
    values = Table("_no_rows", key="key", notes=False, values="_page_values")

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _bonuses_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["bonuses"])

    def _buckets_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["buckets"])

    def _odds_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["odds"])

    def _beyond_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["beyond"])

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _page_values(self) -> dict[str, Any]:
        found = self._found()
        return {name: found[name] for name in ("reducedCosts",)}
