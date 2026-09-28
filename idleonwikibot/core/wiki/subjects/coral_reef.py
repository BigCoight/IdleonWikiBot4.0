"""``Module:CoralReef/data.json``: the Coral Reef, Coral Kid and Dancing Coral.

- **Fish** (`CoralReefFishRepo`): each reef fish and the POW it needs, which the
  game writes as a mantissa and a power of ten.
- **Coral Kid** (`CoralKidUpgradeRepo`): each upgrade's text, marks and all.
- **Dancing Coral** (`DancingCoralRepo`): each coral's cost, bonus text, amount
  per level and the shrine it raises.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.coral_kid_upgrade_repo import CoralKidUpgradeRepo
from idleonwikibot.repos.world7.coral_reef_fish_repo import CoralReefFishRepo
from idleonwikibot.repos.world7.dancing_coral_repo import DancingCoralRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def coral_reef_data(source: Source, version: str) -> DataPage:
    """The reef's fish, Coral Kid's upgrades and the Dancing Corals."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "fish": [
            {"index": one.index, "pow": one.pow_mantissa * 10 ** one.pow_exponent, "mapId": one.map_id}
            for _key, one in source.repo(CoralReefFishRepo).items()
        ],
        "kid": [
            {"index": one.index, "text": said(one.description)}
            for _key, one in source.repo(CoralKidUpgradeRepo).items()
        ],
        "dancing": [
            {"index": one.index, "cost": one.cost, "text": said(one.bonus),
             "perLevel": one.bonus_per_level, "shrine": said(one.shrine)}
            for _key, one in source.repo(DancingCoralRepo).items()
        ],
    }
    return DataPage(
        title="Module:CoralReef/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="CoralReef-data.json",
    )
