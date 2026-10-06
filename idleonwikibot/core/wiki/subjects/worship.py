"""``Module:Worship/data.json``: Worship's tables.

- **Prayers** (`WorshipPrayerRepo`, `ItemRepo`): each prayer in the game's order, the
  soul it costs (by name) and the wave that unlocks it, its bonus and curse with
  their level-1 values, and its highest level. The game's placeholders are left
  out (the repository keys none of them).
- **Totems** (`WorshipTotemRepo`, `MapNameRepo`): each totem's map, the Worship
  level and charge it needs, and the soul its waves drop (`WorshipScreenFacts`:
  ``Soul`` and the totem's number from 1). The game names totems only in their
  pictures; the names are Data:Worship Notes'.
- **Towers** (`ConstructionBuildingRepo`, `WorshipTowerTraitRepo`): tower ``t``
  is the building the screen names it from and its traits: its description,
  level-up materials and two traits with their values.
- **Ranks and sizes** (`WorshipEnemyRepo`): each rank's and size's health
  multiplier, from the rule; the ranks to the highest skull, the sizes by name.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.world3.construction_building_repo import ConstructionBuildingRepo
from idleonwikibot.repos.world3.worship_enemy_repo import (
    ONLY,
    WorshipEnemyRepo,
    WorshipScreenFacts,
)
from idleonwikibot.repos.world3.worship_prayer_repo import WorshipPrayerRepo
from idleonwikibot.repos.world3.worship_totem_repo import WorshipTotemRepo
from idleonwikibot.repos.world7.worship_tower_trait_repo import WorshipTowerTraitRepo

#: A level-up material the game leaves empty.
BLANK = "Blank"


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _screen(source: Source) -> Any:
    screen = source.repo(WorshipScreenFacts).get(ONLY)
    assert screen is not None, "the worship_enemies code fact is missing: run extract --facts-only"
    return screen


def _totems(source: Source, soul: Callable[[str], str]) -> list[dict[str, Any]]:
    screen = _screen(source)
    maps = source.repo(MapNameRepo).as_list
    return [
        {
            "area": str(maps[one.map_index].name),
            "level": one.level_requirement,
            "charge": one.charge_cost,
            "soul": soul(f"{screen.soul_prefix}{screen.soul_from + one.index}"),
        }
        for one in source.repo(WorshipTotemRepo).as_list
    ]


def _towers(source: Source) -> list[dict[str, Any]]:
    buildings = source.repo(ConstructionBuildingRepo).as_list
    first = _screen(source).tower_from
    out = []
    for at, trait in enumerate(source.repo(WorshipTowerTraitRepo).as_list):
        tower = buildings[first + at]
        out.append({
            "name": said(tower.name),
            "text": said(tower.description),
            "materials": [source.item_name(one.item) for one in tower.level_up_req if one.item != BLANK],
            "traits": [
                {"text": said(trait.bonus), "value": trait.bonus_value},
                {"text": said(trait.upgraded_bonus), "value": trait.upgraded_bonus_value},
            ],
        })
    return out


def _enemies(source: Source, kind: str) -> list[dict[str, Any]]:
    return [
        {"number": one.number, "name": one.name, "health": one.health}
        for one in source.repo(WorshipEnemyRepo).as_list if one.kind == kind
    ]


def worship_data(source: Source, version: str) -> DataPage:
    """Worship's prayers, totems, towers, and enemy ranks and sizes."""
    items = source.repo(ItemRepo)

    def soul(key: str) -> str:
        one = items.get(key)
        return said(one.display_name) if one is not None else key

    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "prayers": [
            {
                "name": said(one.name),
                "soul": soul(one.soul),
                "wave": one.unlock_wave,
                "bonus": said(one.bonus),
                "bonusValue": one.base_quantity,
                "curse": said(one.curse),
                "curseValue": one.curse_quantity_per_level,
                "maxLevel": one.max_level,
            }
            for _key, one in source.repo(WorshipPrayerRepo).items()
        ],
        "totems": _totems(source, soul),
        "towers": _towers(source),
        "ranks": _enemies(source, "rank"),
        "sizes": _enemies(source, "size"),
    }
    return DataPage(
        title="Module:Worship/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Worship-data.json",
    )
