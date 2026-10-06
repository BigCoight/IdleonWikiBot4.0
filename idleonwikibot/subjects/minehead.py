"""``Module:Minehead/data.json``: Mr Minehead's Depth Charge upgrades and opponents.

`MineheadUpgradeRepo` holds the thirty upgrades in the order the game lists
them: name, the most levels, the bonus per level the text's `{` stands for,
and the game's text, marks and all; each upgrade's ``curve`` (what ``{``
stands for) and its ``$`` as the upgrades screen fills it
(`MineheadUpgradeFillRepo`). `MineheadOpponentRepo` holds the opponents
in the fight order, and `MineheadOpponentFightRepo` their hit points and a new
account's depth charges; ``lowers`` names the three bonuses that each remove
one depth charge. Each upgrade's ``costFormula`` is its next level at level
``L`` before discounts, at the server's mine cost (``mineCost``, the
``A_MineCost`` the server held when the build was read).
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cost_formula import geometric
from idleonwikibot.core.wiki.curves import curve, fitted_curve
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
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


def minehead_data(source: Source, version: str) -> DataPage:
    """Mr Minehead's upgrades."""
    rules = source.repo(MineheadRulesRepo).by_key.get("minehead")
    server = source.repo(ServerVarRepo).by_key.get(MINE_COST)
    mine_cost = float(server.value) if server is not None and isinstance(server.value, int | float) else None
    fills = {int(one.row): one for one in source.repo(MineheadUpgradeFillRepo).as_list}
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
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
    return DataPage(
        title="Module:Minehead/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Minehead-data.json",
    )
