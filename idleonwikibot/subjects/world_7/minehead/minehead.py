"""``Module:Minehead/data.json``: Mr Minehead's Depth Charge upgrades and opponents.

- **Upgrades** (`MineheadUpgradeRepo`): the thirty upgrades in the order the
  game lists them: picture, name, the most levels, the game's text with its
  `{` and `}` filled from the bonus per level and its `$` as the upgrades
  screen fills it (`MineheadUpgradeFillRepo`), the cost of the next level at
  level ``L`` and of the first level before discounts at the server's mine
  cost (the ``A_MineCost`` the server held when the build was read), and the
  Research level it needs.
- **Opponents** (`MineheadOpponentRepo`, `MineheadOpponentFightRepo`): in the
  fight order, each with its picture, its bonus without the player's own
  figure, its introduction, its hit points and a new account's depth charges;
  under the table, the three bonuses that each remove one depth charge.
"""

from __future__ import annotations

import math
import re
from typing import Any

from idleonwikibot.core.wiki.curves import curve, fitted_curve
from idleonwikibot.core.wiki.effect_notes import fill_note
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.upgrade_caps import cap_fields, cap_lines
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.facts.world_7.minehead.minehead_cost_rule import MINEHEAD_COST
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_7.minehead.minehead_upgrade_fill import (
    MineheadUpgradeFill,
)
from idleonwikibot.overrides.constants import pending
from idleonwikibot.overrides.constants.world_7.minehead import MINEHEAD_NO_LIMIT
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.world_3.equinox.equinox_clouds.equinox_challenge_repo import (
    EquinoxChallengeRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit import (
    GamingSuperbit,
)
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_upgrade import (
    JadeEmporiumUpgrade,
)
from idleonwikibot.repos.world_7.minehead.minehead_opponent import MineheadOpponent
from idleonwikibot.repos.world_7.minehead.minehead_opponent_fight_repo import (
    MineheadOpponentFightRepo,
)
from idleonwikibot.repos.world_7.minehead.minehead_rules_repo import MineheadRulesRepo
from idleonwikibot.repos.world_7.minehead.minehead_upgrade_fill_repo import (
    MineheadUpgradeFillRepo,
)
from idleonwikibot.repos.world_7.minehead.minehead_upgrade_repo import MineheadUpgradeRepo
from idleonwikibot.views.upgrade_caps import row_tops, upgrade_caps

#: The bonuses ``Minehead("Mines_Opp")`` subtracts: Super Bit 66, the
#: Equinox cloud 41 and Jade Emporium upgrade 45.
SUPER_BIT = pending(66)
CLOUD = pending(41)
EMPORIUM = pending(45)

#: The branch answering an upgrade's amount.
MINEHEAD = ("Minehead", "UpgradeQTY")


def _lowers(source: Source) -> list[dict[str, str]]:
    """What removes one depth charge each, by the name each system gives it."""
    found = []
    for repo, at, system, field in (
        (GamingSuperbit, SUPER_BIT, "Super Bit", "name"),
        (EquinoxChallengeRepo, CLOUD, "Equinox cloud", "challenge"),
        (JadeEmporiumUpgrade, EMPORIUM, "Jade Emporium", "name"),
    ):
        rows = source.repo(repo).as_list
        if at < len(rows):
            found.append({"name": str(getattr(rows[at], field)), "system": system})
    return found


def _opponents(source: Source) -> list[dict[str, Any]]:
    opponents = source.repo(MineheadOpponent)
    out = []
    for one in opponents.as_list:
        fight = opponents.part(one, MineheadOpponentFightRepo)
        out.append({
            "order": one.position + 1,
            "name": spaced(one.name),
            "ordinal": spaced(one.ordinal),
            "title": spaced(one.title),
            "bonus": spaced(one.bonus),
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
        return {"text": spaced(fill.sentence), **words}
    if fill.words is not None:
        return {"dollarWords": fill.words, "dollarUnit": fill.unit}
    drawn = fitted_curve(fill.curve)
    note = fill_note(fill.shows, fill.doubled_by)
    noted = {"dollarNote": note} if note else {}
    if drawn is not None:
        return {"dollarCurve": drawn, **({"dollarUnit": fill.unit} if fill.unit else {}), **noted}
    return {"dollarUnread": True, **noted}


#: The server variable the later upgrades' prices grow by, and its least value.
MINE_COST = "A_MineCost"


#: ``UpgCost``, read with an upgrade's level as ``L``.
COST = CostRead(MINEHEAD_COST, "UpgCost", "Research[8][t]")

#: Every discount ``UpgCost`` reads, at none: the published cost is the price before them.
NO_DISCOUNTS: dict[str, object] = {
    'Minehead("UpgradeQTY",26,0)': 0,
    'SushiStuff("RoG_BonusQTY",1,0)': 0,
    'SushiStuff("RoG_BonusQTY",16,0)': 0,
}


def minehead_cost(source: Source, position: int, growth: float, mine_cost: float, most: int) -> RuleCost:
    """Upgrade ``position``'s next level by its level, before discounts: the
    game's Minehead ``UpgCost``, at the server's mine cost."""
    bindings = {**NO_DISCOUNTS, f"server.{MINE_COST}": mine_cost,
                "CustomLists": {"h": {"MineheadUPG": {position: {2: growth}}}}}
    return COST.price(source, [position, 0], bindings, most)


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


class Minehead(Subject):
    """Mr Minehead's upgrades and opponents."""

    place = Place("Minehead")

    upgrades = Table("upgrade_rows", key="name", files={"image_file": "Minehead Upgrade {position}.png"})
    opponents = Table(
        "opponent_rows",
        key="order",
        files={"picture_file": "{opponent_file}"},
        values={"footer": "lowers_line"},
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        """Each upgrade in the game's order, with its fills and its cost formula."""
        source = self.source
        rules = source.repo(MineheadRulesRepo).by_key.get("minehead")
        mine_cost = server_mine_cost(source)
        fills = {int(one.row): one for one in source.repo(MineheadUpgradeFillRepo).as_list}
        caps = upgrade_caps(source, *MINEHEAD, row_tops(source, *MINEHEAD, MINEHEAD_NO_LIMIT))
        out = []
        for at, (_key, one) in enumerate(source.repo(MineheadUpgradeRepo).items()):
            found = _dollar(fills.get(at))
            words, unit = found.get("dollarWords"), found.get("dollarUnit") or ""
            dollar = "curve" if "dollarCurve" in found else "words" if words else None
            # A most past 998 is no limit a player reaches: no To Max line.
            out.append({
                "name": spaced(one.name), "max_level": one.max_level,
                "text": found.get("text", spaced(one.description)),
                "curve": curve("add", per=float(one.bonus_per_level)),
                "dollar": dollar, "dollar_curve": found.get("dollarCurve"), "dollar_unit": found.get("dollarUnit"),
                "dollar_note": found.get("dollarNote"),
                "dollar_words": f"{words[1]}{unit} → {words[-1]}{unit}" if words else None,
                # The next level's price by level, and the first level's, shown until a level is typed.
                "cost_formula": (cost := (
                    minehead_cost(source, at, float(one.cost_exponent), mine_cost, int(one.max_level))
                    if mine_cost is not None else None)) and one.max_level != 1 and cost.formula or None,
                "first_cost": cost and cost.at(0),
                "cost_max": one.max_level if one.max_level <= 998 else None,
                "cost_note": f"Before discounts, at the server's mine cost of {figure(mine_cost, 14)}." if mine_cost else None,
                "research": rules.research_level(at) if rules else None,
                **cap_fields(caps.of(at), cap_lines(spaced(one.name), caps.parts_of(at), one.bonus_per_level)),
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
        return f"Depth charges for a new account; {listed(lowers)} each remove one."
