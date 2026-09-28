"""``Module:Sneaking/data.json``: Sneaking's twins, upgrades, Jade Emporium and items.

- **Twins** (`NinjaTwinRepo`): the floor each character's twin starts on and
  the untie count it needs.
- **Upgrades** (`NinjaUpgradeRepo`): the Ninja Knowledge upgrades, their text,
  amount per level and cost.
- **Emporium** (`JadeEmporiumOrderRepo`, `JadeUpgradeRepo`): the Jade Emporium's
  upgrades in the order the Emporium shows them, placeholders left out.
- **Items** (`NinjaItemRepo`): helmets, weapons and gloves, and charms, each with
  the floors that drop it (`SneakingFloorRepo`) and the chance on each.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world6.ninja_item import NinjaCharm, NinjaHandItem, NinjaHat
from idleonwikibot.repos.world6.jade_emporium_order_repo import JadeEmporiumOrderRepo
from idleonwikibot.repos.world6.jade_upgrade_repo import JadeUpgradeRepo
from idleonwikibot.repos.world6.ninja_item_repo import NinjaItemRepo
from idleonwikibot.repos.world6.ninja_twin_repo import NinjaTwinRepo
from idleonwikibot.repos.world6.ninja_upgrade_repo import NinjaUpgradeRepo
from idleonwikibot.repos.world6.sneaking_floor_repo import SneakingFloorRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _drops(source: Source) -> dict[str, list[dict[str, Any]]]:
    """Each item id's floors (numbered from 1, as the game shows them) and chances."""
    out: dict[str, list[dict[str, Any]]] = {}
    for _key, floor in source.repo(SneakingFloorRepo).items():
        for loot in floor.loot:
            out.setdefault(loot.item, []).append(
                {"floor": floor.floor + 1, "chance": loot.chance}
            )
    return out


def sneaking_data(source: Source, version: str) -> DataPage:
    """Sneaking's twins, upgrades, Jade Emporium and items."""
    drops = _drops(source)
    jade = {
        said(one.name): said(one.bonus)
        for _key, one in source.repo(JadeUpgradeRepo).items()
    }
    items = source.repo(NinjaItemRepo).items()
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "twins": [
            {"slot": one.slot, "startFloor": one.start_floor, "untie": one.untie_required}
            for _key, one in source.repo(NinjaTwinRepo).items()
        ],
        "upgrades": [
            {
                "name": said(one.name),
                "text": said(one.bonus),
                "perLevel": one.bonus_per_level,
                "costBase": one.cost_base,
                "costExponent": one.cost_exponent,
            }
            for _key, one in source.repo(NinjaUpgradeRepo).items()
        ],
        "emporium": [
            {"name": said(slot.upgrade), "text": jade.get(said(slot.upgrade), "")}
            for slot in source.repo(JadeEmporiumOrderRepo).as_list
            if slot.upgrade is not None
        ],
        "hats": [
            {"id": key, "name": said(one.name), "drops": drops.get(key, [])}
            for key, one in items
            if isinstance(one, NinjaHat)
        ],
        "hands": [
            {
                "id": key,
                "name": said(one.name),
                "hand": one.hand_kind,
                "base": one.base_value,
                "drops": drops.get(key, []),
            }
            for key, one in items
            if isinstance(one, NinjaHandItem)
        ],
        "charms": [
            {
                "id": key,
                "name": said(one.name),
                "text": said(one.bonus),
                "base": one.base_value,
                "growth": one.growth,
                "drops": drops.get(key, []),
            }
            for key, one in items
            if isinstance(one, NinjaCharm)
        ],
    }
    return DataPage(
        title="Module:Sneaking/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Sneaking-data.json",
    )
