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
first and its highest level. The keys the unconverted ``Module:Tesseract``
reads (upgrades, rules) are published beside the declared table until nothing
reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import level_plus
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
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
            "costFormula": cost_formula(index, one),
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
        "upgrade_rows", key="name", caption="All Tesseract upgrades", max_level="max_level",
        columns=[
            col.picture("Image", file="ArcaneUpg{index}.png", id="image"),
            col.plain("Name", "name"),
            # } is the bonus as a multiplier; $ the screen fills from a rule of its own.
            col.text("Bonus", "text", id="bonus", without_totals=True, fill={
                "{": col.per_level(field="per_level"),
                "}": col.per_level(field="per_level", scale=0.01, before="(1 + ", after=")"),
                "$": col.choose(by=Field("dollar"), kinds={
                    "amount": col.amount(field="prisma_base", after=Field("dollar_after")),
                    "per": col.per_level(field="per_level", before=Field("dollar_before"),
                                         after=Field("dollar_after")),
                    "hundredths": col.per_level(field="per_level", scale=0.01, before=Field("dollar_before"),
                                                after=Field("dollar_after")),
                }),
            }),
            # Typed a level, the tachyons it costs: the formula, before discounts.
            col.costs("Tachyon Type", id="tachyon", formula="cost_formula", max="max_level",
                      unit=Field("cost_unit"), note="Before discounts.",
                      today=col.picture(file="{cost_name}.png", id="tachyon_image", size=32, name="cost_name")),
            col.amount("Upg To Unlock", "requires"),
            col.amount("Max level", "max_level", id="max", empty=""),
        ],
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

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Tesseract`` reads until its table is drawn from ``_tables``."""
        return {"upgrades": _upgrades(self.source), "rules": rules(self.source)}
