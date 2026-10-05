"""``Module:Tesseract/data.json``: the Arcane Cultist's Tesseract upgrades.

- **Upgrades** (`TesseractUpgradeRepo`): each upgrade in the game's order, with
  its index (its picture's number), its text, amount per level, the upgrades it needs bought first, and its highest
  level (``None`` where the game's 999999 stands for no highest level), and the
  cost of a level in tachyons as a formula on ``L`` (``costFormula``, in the
  calculator gadget's language): the game's ``ArcaneUpgCost``,
  ``3 × 1.04^index × (L + (base + L) × (growth + 0.01)^L)``, before the
  player's masterclass discounts and the Arcane bonus that cuts it. A slot the
  game holds for an unwritten upgrade (``These pages are missing...``) is left out.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.cost_formula import level_plus
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.misc.tiered_upgrade import TesseractUpgrade
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.tesseract_rules_repo import TesseractRulesRepo
from idleonwikibot.repos.misc.upgrades.tesseract_upgrade_repo import TesseractUpgradeRepo
from idleonwikibot.repos.talent.talent_repo import TalentRepo

#: The game's highest level for an upgrade that has none.
NO_HIGHEST_LEVEL = 999999

#: The text of an upgrade the game has not written yet; such a slot is left out.
PLACEHOLDER = "These pages are missing..."


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


#: ``ArcaneUpgCost``'s price for the upgrade at ``index``: ``3 × STEP^index``
#: times the level's own price, whose growth is the table's plus ``GROWTH_ADD``.
TIMES, STEP, GROWTH_ADD = 3, 1.04, 0.01


def cost_formula(index: int, one: TesseractUpgrade) -> str:
    """The cost of the next level at level ``L``, before discounts: ``ArcaneUpgCost``."""
    return level_plus(float(one.base_cost), float(one.cost_scaling) + GROWTH_ADD, TIMES * STEP**index)


#: The items the upgrades are bought with: ``Tach<cost type>``.
COST_ITEM = "Tach"


def cost_item(items: ItemRepo, cost_type: float) -> dict[str, str]:
    """The tachyon an upgrade costs: its item id and the game's name for it."""
    item_id = f"{COST_ITEM}{int(cost_type)}"
    item = items.get(item_id)
    return {"id": item_id, "name": said(item.display_name) if item is not None else item_id}


def rules(source: Source) -> dict[str, object] | None:
    """The code's rules for the five upgrades the screen fills from code, and Tenteyecle's name."""
    found = source.repo(TesseractRulesRepo).by_key.get("tesseract")
    if found is None:
        return None
    talent = source.repo(TalentRepo).by_key.get(str(found.tenteyecle_talent))
    return {
        "prismaBase": found.prisma_base,
        "prismaGrowth": found.prisma_growth,
        "prismaMultBase": found.prisma_mult_base,
        "prismaMultCap": found.prisma_mult_cap,
        "chargeStart": found.charge_start,
        "chargeFloor": found.charge_floor,
        "chargeBonusCap": found.charge_bonus_cap,
        "tenteyecleTalent": said(talent.name) if talent is not None else None,
        "cosmosBase": found.cosmos_base,
    }


def tesseract_data(source: Source, version: str) -> DataPage:
    """The Tesseract's upgrades."""
    items = source.repo(ItemRepo)
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": [
            {
                "index": index,
                "name": said(one.name),
                "text": said(one.description),
                "cost": cost_item(items, one.cost_type),
                "perLevel": one.value,
                "requires": one.unlock_requirement,
                "maxLevel": None if one.max_level == NO_HIGHEST_LEVEL else one.max_level,
                "costFormula": cost_formula(index, one),
            }
            for index, one in enumerate(source.repo(TesseractUpgradeRepo).as_list)
            if isinstance(one, TesseractUpgrade) and said(one.description) != PLACEHOLDER
        ],
        "rules": rules(source),
    }
    return DataPage(
        title="Module:Tesseract/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Tesseract-data.json",
    )
