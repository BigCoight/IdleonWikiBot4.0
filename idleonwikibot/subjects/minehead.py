"""``Module:Minehead/data.json``: Mr Minehead's Depth Charge upgrades and opponents.

- **Upgrades** (`MineheadUpgradeRepo`): the thirty upgrades in the order the
  game lists them: picture, name, the most levels, the game's text with its
  `{` and `}` filled from the bonus per level and its `$` as the upgrades
  screen fills it (`MineheadUpgradeFillRepo`), the cost of the next level at
  level ``L`` before discounts at the server's mine cost (the ``A_MineCost``
  the server held when the build was read), and the Research level it needs.
- **Opponents** (`MineheadOpponentRepo`, `MineheadOpponentFightRepo`): in the
  fight order, each with its picture, its bonus without the player's own
  figure, its introduction, its hit points and a new account's depth charges;
  under the table, the three bonuses that each remove one depth charge.

The keys the unconverted ``Module:Minehead`` reads (upgrades, mineCost,
opponents, lowers) are published beside the declared tables until nothing
reads them.
"""

from __future__ import annotations

import math
import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import geometric
from idleonwikibot.core.wiki.curves import curve, fitted_curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.minehead_upgrade_fill import MineheadUpgradeFill
from idleonwikibot.repos.equinox.equinox_challenge_repo import EquinoxChallengeRepo
from idleonwikibot.repos.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.world5.gaming_superbit_repo import GamingSuperbitRepo
from idleonwikibot.repos.world6.jade_emporium_upgrade_repo import JadeEmporiumUpgradeRepo
from idleonwikibot.repos.world7.minehead_opponent_fight_repo import (
    MineheadOpponentFightRepo,
)
from idleonwikibot.repos.world7.minehead_opponent_repo import MineheadOpponentRepo
from idleonwikibot.repos.world7.minehead_rules_repo import MineheadRulesRepo
from idleonwikibot.repos.world7.minehead_upgrade_fill_repo import MineheadUpgradeFillRepo
from idleonwikibot.repos.world7.minehead_upgrade_repo import MineheadUpgradeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


#: The bonuses ``Minehead("Mines_Opp")`` subtracts: Super Bit 66, the
#: Equinox cloud 41 and Jade Emporium upgrade 45.
SUPER_BIT, CLOUD, EMPORIUM = 66, 41, 45


def _lowers(source: Source) -> list[dict[str, str]]:
    """What removes one depth charge each, by the name each system gives it."""
    found = []
    for repo, at, system, field in (
        (GamingSuperbitRepo, SUPER_BIT, "Super Bit", "name"),
        (EquinoxChallengeRepo, CLOUD, "Equinox cloud", "challenge"),
        (JadeEmporiumUpgradeRepo, EMPORIUM, "Jade Emporium", "name"),
    ):
        rows = source.repo(repo).as_list
        if at < len(rows):
            found.append({"name": str(getattr(rows[at], field)), "system": system})
    return found


def _opponents(source: Source) -> list[dict[str, Any]]:
    fights = source.repo(MineheadOpponentFightRepo).by_key
    out = []
    for one in source.repo(MineheadOpponentRepo).as_list:
        fight = fights.get(str(one.position))
        out.append({
            "order": one.position + 1,
            "name": said(one.name),
            "ordinal": said(one.ordinal),
            "title": said(one.title),
            "bonus": said(one.bonus),
            "amount": one.bonus_amount,
            "hitPoints": fight.hit_points if fight else None,
            "depthCharges": fight.depth_charges if fight else None,
        })
    return out


def _dollar(fill: MineheadUpgradeFill | None) -> dict[str, Any]:
    """An upgrade's ``$`` as its row publishes it.

    ``dollarCurve`` (and ``dollarUnit`` after it) where the screen computes it
    from the upgrade's level; ``dollarWords`` where it picks a word from a list
    by the level (from level 0); ``dollarUnread`` where it reads the player or
    follows a curve the notation does not write. A fill that writes the whole
    description gives the row's ``text`` (`MineheadUpgradeFill.sentence`).
    """
    if fill is None:
        return {}
    if fill.sentence is not None:
        words = {"dollarWords": fill.words, "dollarUnit": fill.unit} if fill.words is not None else {}
        return {"text": said(fill.sentence), **words}
    if fill.words is not None:
        return {"dollarWords": fill.words, "dollarUnit": fill.unit}
    drawn = fitted_curve(fill.curve)
    if drawn is not None:
        return {"dollarCurve": drawn, **({"dollarUnit": fill.unit} if fill.unit else {})}
    return {"dollarUnread": True}


#: The server variable the later upgrades' prices grow by, and its least value.
MINE_COST = "A_MineCost"


def minehead_cost_formula(position: int, growth: float, mine_cost: float) -> str:
    """Upgrade ``position``'s next level at level ``L``, before discounts: the
    game's Minehead ``UpgCost``, ``(5 + t + max(0, t − 2)^1.3) × 2^max(0, t − 4)
    × max(1, mine cost)^max(0, t − 9) × growth^L``, the mine cost the server's."""
    t = position
    first = (5 + t + max(0, t - 2) ** 1.3) * 2 ** max(0, t - 4) * max(1.0, mine_cost) ** max(0, t - 9)
    return geometric(first, growth)


def server_mine_cost(source: Source) -> float | None:
    """The server's ``A_MineCost`` when the build was read."""
    server = source.repo(ServerVarRepo).by_key.get(MINE_COST)
    return float(server.value) if server is not None and isinstance(server.value, int | float) else None


def _without_readout(text: str) -> str:
    """An opponent's bonus without the sentence reporting the player's own figure
    ("Current Research AFK rate: $%.", "Based on your current weapon, you're
    getting $x Damage"): the wiki has no save to fill it from."""
    text = re.sub(r"\s*Current [^@.!]*?\$%?\.?", "", text)
    return re.sub(r"\s*Based on your current [^@]*?\$x? Damage", "", text)


def _listed(items: list[str]) -> str:
    """``a``, ``a and b``, ``a, b and c``."""
    if len(items) <= 1:
        return items[0] if items else ""
    return ", ".join(items[:-1]) + " and " + items[-1]


class Minehead(Subject):
    """Mr Minehead's upgrades and opponents."""

    upgrades = Table(
        "upgrade_rows", key="name", caption="Upgrades", max_level="max_level",
        columns=[
            col.picture('colspan="2" | Name', file="Minehead Upgrade {position}.png", id="image"),
            col.plain(None, "name"),
            col.amount("Max Level", "max_level", id="max"),
            # { is the bonus, } the bonus as a multiplier, $ what the screen fills:
            # a curve of the level with its unit, or the words it picks by the
            # level, shown as their range from level 1. A $ the screen fills from
            # the player is left unfilled.
            col.text("Description", "text", id="effect", fill={
                "{": col.per_level(field="curve"),
                "}": col.per_level(field="curve", form="multi"),
                "$": col.choose(by=Field("dollar"), kinds={
                    "curve": col.per_level(field="dollar_curve", after=Field("dollar_unit")),
                    "words": col.plain(field="dollar_words"),
                }),
            }, costs=col.costs(formula="cost_formula", max="cost_max", note=Field("cost_note"))),
            col.amount("Research Level Required", "research"),
        ],
    )
    opponents = Table(
        "opponent_rows", key="order", caption="Opponents & Bonuses", footer="lowers_line", footer_small=True,
        columns=[
            col.picture("Minehead", file="{opponent_file}", id="picture", size=80),
            # { is the amount, } the amount as a multiplier, to two places as the
            # fight screen draws it (1.10x).
            col.text("Bonus", "bonus", role="long", fill={
                "{": col.number(field="amount", format="%.10g"),
                "}": col.number(field="amount", format="%.2f", scale=0.01, offset=1),
            }),
            col.plain("Introduction", "intro", role="long"),
            col.amount("Hp", "hit_points", id="hp"),
            col.amount("Depth Charges", "depth_charges", id="charges"),
        ],
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        """Each upgrade in the game's order, with its fills and its cost formula."""
        source = self.source
        rules = source.repo(MineheadRulesRepo).by_key.get("minehead")
        mine_cost = server_mine_cost(source)
        fills = {int(one.row): one for one in source.repo(MineheadUpgradeFillRepo).as_list}
        out = []
        for at, (_key, one) in enumerate(source.repo(MineheadUpgradeRepo).items()):
            found = _dollar(fills.get(at))
            words, unit = found.get("dollarWords"), found.get("dollarUnit") or ""
            dollar = "curve" if "dollarCurve" in found else "words" if words else None
            # A most past 998 is no limit a player reaches: no To Max line.
            out.append({
                "name": said(one.name), "max_level": one.max_level,
                "text": found.get("text", said(one.description)),
                "curve": curve("add", per=float(one.bonus_per_level)),
                "dollar": dollar, "dollar_curve": found.get("dollarCurve"), "dollar_unit": found.get("dollarUnit"),
                "dollar_words": f"{words[1]}{unit} → {words[-1]}{unit}" if words else None,
                "cost_formula": (minehead_cost_formula(at, float(one.cost_exponent), mine_cost)
                                 if mine_cost is not None and one.max_level != 1 else None),
                "cost_max": one.max_level if one.max_level <= 998 else None,
                "cost_note": f"Before discounts, at the server's mine cost of {mine_cost:.14g}." if mine_cost else None,
                "research": rules.research_level(at) if rules else None,
            })
        return out

    def opponent_rows(self) -> list[dict[str, Any]]:
        """Each opponent in the fight order, keyed by its place: two are called Brainhead."""
        out = _opponents(self.source)
        for one in out:
            one["intro"] = f"Your {one['ordinal']} opponent {one['title']} {one['name']}"
            one["bonus"] = _without_readout(one["bonus"])
            # Below 100 million the screen writes the hit points whole, rounded
            # (CommaNotation); above, in its notation.
            hit_points = one["hitPoints"]
            one["hit_points"] = math.floor(hit_points + 0.5) if hit_points is not None and hit_points < 1e8 else hit_points
            one["depth_charges"] = one["depthCharges"]
        return out

    def opponent_file(self, one: dict[str, Any]) -> str:
        """An opponent's picture: ``minehead_<name>.png``, a later opponent of the same name numbered from 2."""
        same = [other for other in _opponents(self.source) if other["name"] == one["name"]]
        number = next(at for at, other in enumerate(same, 1) if other["order"] == one["order"])
        return f"minehead_{one['name']}{f' {number}' if number > 1 else ''}.png"

    def lowers_line(self, _rows: object) -> str | None:
        """The line under the opponents: what removes one depth charge each."""
        lowers = [f"''{one['name']}'' ({one['system']})" for one in _lowers(self.source)]
        if not lowers:
            return None
        return f"Depth charges for a new account; {_listed(lowers)} each remove one."

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Minehead`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        rules = source.repo(MineheadRulesRepo).by_key.get("minehead")
        mine_cost = server_mine_cost(source)
        fills = {int(one.row): one for one in source.repo(MineheadUpgradeFillRepo).as_list}
        return {
            "upgrades": [
                {
                    "name": said(one.name),
                    "maxLevel": one.max_level,
                    "perLevel": one.bonus_per_level,
                    "costExponent": one.cost_exponent,
                    "costFormula": (minehead_cost_formula(at, float(one.cost_exponent), mine_cost)
                                    if mine_cost is not None else None),
                    "text": said(one.description),
                    "research": rules.research_level(at) if rules else None,
                    "curve": curve("add", per=float(one.bonus_per_level)),
                    **_dollar(fills.get(at)),
                }
                for at, (_key, one) in enumerate(source.repo(MineheadUpgradeRepo).items())
            ],
            "mineCost": mine_cost,
            "opponents": _opponents(source),
            "lowers": _lowers(source),
        }
