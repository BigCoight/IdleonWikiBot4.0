"""``Module:CoralReef/data.json``: the Coral Reef, Coral Kid and Dancing Coral.

- **Fish** (`CoralReefFishRepo`, `MapNameRepo`): each reef fish, the POW it
  needs (a mantissa and a power of ten in the game) and the map its cage is on.
- **Coral Kid** (`CoralKidUpgradeRepo`, `CoralRulesRepo`): each upgrade's text,
  and from the game's code its cost, cost growth, bonus curve and unlock.
- **Dancing Coral** (`DancingCoralUpgradeRepo`, `CoralRulesRepo`): each coral's cost,
  bonus text, amount per level, the shrine it raises and by how many levels,
  and the shrine level its bonus counts from.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.coral_rules import CoralRules
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.world7.coral_kid_upgrade_repo import CoralKidUpgradeRepo
from idleonwikibot.repos.world7.coral_reef_fish_repo import CoralReefFishRepo
from idleonwikibot.repos.world7.coral_rules_repo import CoralRulesRepo
from idleonwikibot.repos.world7.dancing_coral_upgrade_repo import DancingCoralUpgradeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def kid_rules(rules: CoralRules | None, index: int) -> dict[str, Any]:
    """A Coral Kid upgrade's cost, cost growth, bonus curve and unlock, from the game's code."""
    if rules is None or index >= len(rules.kid_bonuses):
        return {}
    first = index == 0
    return {
        "cost": rules.kid_base * rules.kid_position_growth**index,
        "costGrowth": rules.kid_level_growth[index],
        "bonus": rules.kid_bonuses[index].model_dump(exclude_none=True),
        "unlockLevel": None if first else rules.kid_unlock_levels[index],
        "unlockCost": rules.kid_first_cost if first else None,
        "unlockChance": rules.kid_first_chance if first else None,
    }


def coral_reef_data(source: Source, version: str) -> DataPage:
    """The reef's fish, Coral Kid's upgrades and the Dancing Corals."""
    rules = source.repo(CoralRulesRepo).by_key.get("coral")
    maps = source.repo(MapNameRepo).as_list
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "fish": [
            {"index": one.index, "pow": one.pow_mantissa * 10 ** one.pow_exponent, "mapId": one.map_id,
             "place": said(maps[int(one.map_id)].name) if int(one.map_id) < len(maps) else None}
            for _key, one in source.repo(CoralReefFishRepo).items()
        ],
        "kid": [
            {"index": one.index, "text": said(one.description), **kid_rules(rules, one.index)}
            for _key, one in source.repo(CoralKidUpgradeRepo).items()
        ],
        "dancing": [
            {"index": one.index, "cost": one.cost, "text": said(one.bonus),
             "perLevel": one.bonus_per_level, "shrine": said(one.shrine),
             "currency": (said(rules.dancing_currencies[one.index])
                          if rules and one.index < len(rules.dancing_currencies) else None),
             "shrineLevels": rules.shrine_levels if rules else None,
             "bonusFrom": rules.bonus_from if rules else None}
            for _key, one in source.repo(DancingCoralUpgradeRepo).items()
        ],
    }
    return DataPage(
        title="Module:CoralReef/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="CoralReef-data.json",
    )
