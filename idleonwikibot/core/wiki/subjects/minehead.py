"""``Module:Minehead/data.json``: Mr Minehead's Depth Charge upgrades.

`MineheadUpgradeRepo` holds the thirty upgrades in the order the game lists
them: name, the most levels, the bonus per level the text's `{` stands for,
and the game's text, marks and all.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.minehead_rules_repo import MineheadRulesRepo
from idleonwikibot.repos.world7.minehead_upgrade_repo import MineheadUpgradeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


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
    }
    return DataPage(
        title="Module:Minehead/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Minehead-data.json",
    )
