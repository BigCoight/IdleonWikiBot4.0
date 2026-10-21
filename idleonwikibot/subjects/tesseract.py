"""``Module:Tesseract/data.json``: the Arcane Cultist's Tesseract upgrades.

- **Upgrades** (`TesseractUpgradeRepo`): each upgrade in the game's order, with
  its index (its picture's number), its text, amount per level, the upgrades it needs bought first, and its highest
  level (``None`` where the game's 999999 stands for no highest level), and the
  cost of a level in tachyons as a formula on ``L`` (``costFormula``, in the
  calculator gadget's language): the game's ``ArcaneUpgCost``,
  ``3 × 1.04^index × (L + (base + L) × (growth + 0.01)^L)``, before the
  player's masterclass discounts and the Arcane bonus that cuts it. A slot the
  game holds for an unwritten upgrade (``These pages are missing...``) is left out.

The table draws each upgrade's picture, name, bonus (the game's text without
its running totals, its ``$`` filled from the code's rules where the screen
fills it from a rule of its own), the tachyon it costs, the upgrade it needs
first and its highest level.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.rule_formula import CostRead
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world7.table_rules import ARCANE_COST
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
COST = CostRead(ARCANE_COST, "ArcaneUpgCost", "Arcane[Math.round(t)]")

#: The discounts ``ArcaneUpgCost`` reads, at none.
NO_DISCOUNTS: dict[str, object] = {
    'Summoning("First3MC_CostRedux",0,0)': 1,
    'Summoning("AllMasterclassCostRedux",0,0)': 1,
    'ArcaneType("ArcaneUpgBonus",49,0)': 0,
    "getLOG(OptionsListAccount[392])": 0,
}


def cost_formula(source: Source, index: int, one: TesseractUpgrade) -> str:
    """The cost of the next level at level ``L``, before discounts: ``ArcaneUpgCost``."""
    row = {index: {1: float(one.base_cost), 2: float(one.cost_scaling)}}
    return COST.price(source, [index, 0], {**NO_DISCOUNTS, "CustomLists": {"h": {"ArcaneUpg": row}}}).formula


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


def _upgrades(source: Source) -> list[dict[str, Any]]:
    items = source.repo(ItemRepo)
    return [
        {
            "index": index,
            "name": said(one.name),
            "text": said(one.description),
            "cost": cost_item(items, one.cost_type),
            "perLevel": one.value,
            "requires": one.unlock_requirement,
            "maxLevel": None if one.max_level == NO_HIGHEST_LEVEL else one.max_level,
            "costFormula": cost_formula(source, index, one),
        }
        for index, one in enumerate(source.repo(TesseractUpgradeRepo).as_list)
        if isinstance(one, TesseractUpgrade) and said(one.description) != PLACEHOLDER
    ]


def _figure(value: Any) -> str:
    return f"{float(value):.10g}"


def _dollar(index: int, rule: dict[str, Any] | None) -> dict[str, Any]:
    """The ``$`` of the upgrades the screen fills from a rule of its own, by the game's index."""
    if rule is None:
        return {}
    if index == 3:
        return {"dollar": "amount", "dollar_after": f" (each Prisma Bubble found makes the next "
                                                    f"{_figure(rule['prismaGrowth'])}x rarer)"}
    if index == 7:
        return {"dollar": "per", "dollar_after": f" (at most the {rule['tenteyecleTalent'] or 'talent'} talent's chance)"}
    if index == 13:
        return {"dollar": "per", "dollar_before": f"{_figure(rule['chargeStart'])} − ",
                "dollar_after": f" (counted to {_figure(rule['chargeBonusCap'])}, at least "
                                f"{_figure(rule['chargeFloor'])} kills)"}
    if index == 40:
        return {"dollar": "hundredths", "dollar_before": f"({_figure(rule['cosmosBase'])} + ", "dollar_after": ")"}
    if index == 45:
        return {"dollar": "hundredths", "dollar_before": f"({_figure(rule['prismaMultBase'])} + ",
                "dollar_after": f", at most {_figure(rule['prismaMultCap'])})"}
    if index == 58:
        return {"dollar": "per"}
    return {}


class Tesseract(Subject):
    """The Arcane Cultist's Tesseract upgrades."""

    upgrades = Table(
        "upgrade_rows",
        key="name",
        files={"image_file": "ArcaneUpg{index}.png", "tachyon_image_file": "{cost_name}.png"},
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        """Each written upgrade, with the fills its screen draws from code."""
        rule = rules(self.source)
        out = []
        for one in _upgrades(self.source):
            out.append({
                "index": one["index"], "name": one["name"], "text": one["text"], "per_level": one["perLevel"],
                "requires": one["requires"], "max_level": one["maxLevel"], "cost_formula": one["costFormula"],
                "cost_name": one["cost"]["name"], "cost_unit": "x " + one["cost"]["name"],
                "prisma_base": rule["prismaBase"] if rule else None,
                "dollar": None, "dollar_before": None, "dollar_after": None,
                **_dollar(one["index"], rule),
            })
        return out
