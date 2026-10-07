"""``Module:Arcade/data.json``: the arcade's gold ball shop and its buckets.

The buckets are `ArcadeRewardRepo`'s rewards per tier (amount and chance, as
the bucket's panel shows them) with what each hands out from
`ArcadeGrantFacts`: its items, each with its share of the reward where the code
picks one of several, or the kind of grant (portal, account slot, currency,
gems, money, a picture placed on the board).

The odds (`ArcadeOddsRepo`) are each reward's expected count per ball
launched, the balls its portals and the jackpot drop included, from the ball's
own motion; a reward that hands out one of several items keeps them, each with
its own figure.
"""

from __future__ import annotations

import functools
from collections.abc import Container
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, number, total
from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.arcade.arcade_bonus_cost_repo import ArcadeBonusCostRepo
from idleonwikibot.repos.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.arcade.arcade_grant_facts import ArcadeGrantFacts
from idleonwikibot.repos.arcade.arcade_odds_repo import ArcadeOddsRepo
from idleonwikibot.repos.arcade.arcade_reward_repo import ArcadeRewardRepo

#: What the arcade caps a shop bonus at. The game's own `ArcadeCost` returns a
#: flat 5 once a bonus reaches this, which is the branch that says where the top
#: is; the Arcade article says the same in words.
ARCADE_MAX_LEVEL = 100


#: `ArcadeCost` by the index it tests, in the order it tests them. Each is what
#: buying the next level costs at level ``L``, before the Gold Ball Stamp's
#: discount -- that reads a save and is not a fact about the bonus.
#:
#: Order matters and the game's is kept: 39 is tested before the ranges, and
#: `>= 70` before `>= 62` before `>= 55`, so a row is priced by the first branch
#: that claims it.
_ARCADE_COSTS: tuple[tuple[Container[int], float, float, float], ...] = (
    #: (which rows, flat, per level, exponent)
    ((39,), 5, 3, 0),
    ((51, 54), 10, 5, 1.43),
    (range(70, 1000), 20, 10, 1.92),
    (range(62, 70), 20, 10, 1.69),
    (tuple(one for one in range(55, 62) if one not in (60, 61)), 20, 10, 1.83),
)


_ARCADE_STANDARD: tuple[float, float, float] = (5, 3, 1.3)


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


def _arcade_cost_formula(at: int) -> str:
    """What buying the next level of an arcade bonus costs at level ``L``, as a formula.

    From the game's ``ArcadeCost``, in the calculator gadget's language
    (:mod:`core.wiki.cost_formula`). Rounded with ``jsround``, the game's
    ``Math.round`` -- halves up -- rather than the way Python rounds, which is
    half to even and would be a coin toss off on every level ending in .5.
    """
    flat, rate, power = _ARCADE_STANDARD
    for which, one_flat, one_rate, one_power in _ARCADE_COSTS:
        if at in which:
            flat, rate, power = one_flat, one_rate, one_power
            break
    grows = f" + pow(L, {number(power)})" if power else ""
    return check(f"jsround({number(flat)} + {number(rate)} * L{grows})")


def _arcade_cost_to_max(at: int) -> int:
    """Every gold ball a bonus costs, from nothing to full: :func:`_arcade_cost_formula` summed.

    **Levels 0 to 99, not 1 to 100.** The cost of the next level is worked out
    from the level you are on, so the hundredth is bought at level 99; the
    ``level == 100`` branch returns a flat 5, which is what a maxed bonus shows
    rather than a price anybody pays.

    The wiki's Arcade article totals levels 1 to 100 instead and so prints every
    figure one step high -- 33,155 for a standard bonus where the game charges
    32,457.
    """
    return int(total(_arcade_cost_formula(at), 0, ARCADE_MAX_LEVEL))


def arcade_shop_rows(source: Source) -> list[dict[str, Any]]:
    """Every bonus the arcade's gold ball shop sells.

    ``order`` counts from 1, which is what the wiki numbers its pictures by:
    ``Gold Ball Shop 28.png`` is the 28th, and the game's own row 27.

    ``bonus`` is the game's sentence with its ``+{`` taken off -- the mark is
    where the running game writes your current total, and the words after it are
    what the bonus does. ``maxBonus`` is the curve at level 100, and
    ``isPercent`` says whether the mark stood in front of a ``%``, because a
    page printing *15* where the game means *15%* has published a wrong number.

    ``costFormula`` is what the next level costs at level ``L``, in the
    calculator gadget's language, and ``costToMax`` is it summed over the
    whole hundred levels. The Gold Ball Stamp discounts it by up to 40%,
    which reads a save and is left out.

    ``curve`` is the bonus at a level as ``Module:PerLevel`` fills it (none for
    a kind it has no curve for). The curve is published beside the value it
    produces, so a page wanting the bonus at some other level has what it
    needs and cannot disagree with this one.
    """
    rows: list[dict[str, Any]] = []
    for at, one in enumerate(source.repo(ArcadeBonusRepo).as_list):
        effect = str(one.effect).replace("_", " ").strip()
        said = effect.removeprefix("+{").strip()
        curve = one.scaling
        rows.append(
            {
                "order": at + 1,
                "bonus": said.removeprefix("%").strip() if said.startswith("%") else said,
                "effect": effect,
                "isPercent": 1 if said.startswith("%") else 0,
                "maxBonus": whole(curve.at(ARCADE_MAX_LEVEL)) if curve else None,
                "maxLevel": ARCADE_MAX_LEVEL,
                "costToMax": _arcade_cost_to_max(at),
                "costFormula": _arcade_cost_formula(at),
                "func": str(curve.func) if curve else "",
                "x1": whole(curve.x1) if curve else None,
                "x2": whole(curve.x2) if curve else None,
                "curve": _arcade_curve(str(curve.func), whole(curve.x1), whole(curve.x2)) if curve else None,
            }
        )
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
    """Each bucket's rewards, in the panel's order."""
    tiers: dict[int, list[dict[str, Any]]] = {}
    for one in source.repo(ArcadeRewardRepo).as_list:
        chance = float(one.chance) / 100
        tiers.setdefault(int(one.tier), []).append({
            "id": str(one.id), "picture": int(str(one.id)[1:]) + 1,
            "amount": one.amount, "chance": chance, **_grant(source, str(one.id), chance),
        })
    return [{"tier": tier, "rewards": rewards} for tier, rewards in sorted(tiers.items())]


def arcade_odds(source: Source) -> list[dict[str, Any]]:
    """Each reward's expected count per ball launched, the likeliest first."""
    rewards: dict[str, dict[str, Any]] = {}
    for one in source.repo(ArcadeOddsRepo).as_list:
        row = rewards.setdefault(one.reward, {"id": one.reward, "picture": int(one.reward[1:]) + 1, "perLaunch": 0.0})
        row["perLaunch"] += float(one.per_launch)
        if one.item:
            row.setdefault("items", []).append({"item": source.item_name(one.item), "perLaunch": float(one.per_launch)})
    return sorted(rewards.values(), key=lambda row: -row["perLaunch"])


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
        # Each bonus's cost to max with the Gold Ball Stamp's most reduction, in the bonuses' order.
        "reducedCosts": [one.cost_to_max_reduced for one in source.repo(ArcadeBonusCostRepo).as_list],
    }


class Arcade(Subject):
    """``Module:Arcade/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Arcade`` draws them itself."""

    bonuses = Table("_bonuses_rows", key="order", notes=False)
    buckets = Table("_buckets_rows", key="tier", notes=False)
    odds = Table("_odds_rows", key="id", notes=False)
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

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _page_values(self) -> dict[str, Any]:
        found = self._found()
        return {name: found[name] for name in ("reducedCosts",)}

    def module_keys(self) -> dict[str, Any]:
        """The keys the module drew from before it read the tables, kept until
        the module reading the tables is live."""
        return dict(self._found())
