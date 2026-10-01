"""``Module:Minehead/data.json``: Mr Minehead's Depth Charge upgrades and opponents.

`MineheadUpgradeRepo` holds the thirty upgrades in the order the game lists
them: name, the most levels, the bonus per level the text's `{` stands for,
and the game's text, marks and all. `MineheadOpponentRepo` holds the opponents
in the fight order, and `MineheadOpponentFightRepo` their hit points and a new
account's depth charges; ``lowers`` names the three bonuses that each remove
one depth charge.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.equinox.equinox_challenge_repo import EquinoxChallengeRepo
from idleonwikibot.repos.world5.gaming_superbit_repo import GamingSuperbitRepo
from idleonwikibot.repos.world6.jade_emporium_upgrade_repo import JadeEmporiumUpgradeRepo
from idleonwikibot.repos.world7.minehead_opponent_fight_repo import (
    MineheadOpponentFightRepo,
)
from idleonwikibot.repos.world7.minehead_opponent_repo import MineheadOpponentRepo
from idleonwikibot.repos.world7.minehead_rules_repo import MineheadRulesRepo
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
            found.append({"name": said(getattr(rows[at], field)), "system": system})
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


def minehead_data(source: Source, version: str) -> DataPage:
    """Mr Minehead's upgrades."""
    rules = source.repo(MineheadRulesRepo).by_key.get("minehead")
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": [
            {
                "name": said(one.name),
                "maxLevel": one.max_level,
                "perLevel": one.bonus_per_level,
                "costExponent": one.cost_exponent,
                "text": said(one.description),
                "research": rules.research_level(at) if rules else None,
            }
            for at, (_key, one) in enumerate(source.repo(MineheadUpgradeRepo).items())
        ],
        "opponents": _opponents(source),
        "lowers": _lowers(source),
    }
    return DataPage(
        title="Module:Minehead/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Minehead-data.json",
    )
