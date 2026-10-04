"""``Module:UpgradeVault/data.json``: the Upgrade Vault's upgrades.

- **Upgrades** (`VaultUpgradeRepo`): each upgrade in the game's order, with its
  two lines of text, amount per level, highest level, the upgrades it needs
  bought first, its base cost and cost growth per level, the cost of a level as
  a formula on ``L`` (``costFormula``, in the calculator gadget's language) and
  the total cost summed from it, and from the game's code the Vault Mastery
  that boosts it and any extra levels its bonus has.
- **Glimbo** (`MineheadGlimboTradeRepo`): each of Glimbo's trades: the item it
  takes, the vault upgrade whose most levels it raises, and whether that raise
  is doubled by the Glimbo VIP Pass (``bogo``).
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.cost_formula import check, number, total
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.misc.tiered_upgrade import VaultUpgrade
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.upgrades.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.world7.minehead_glimbo_trade_repo import MineheadGlimboTradeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def cost_formula(one: VaultUpgrade) -> str | None:
    """The cost of the next level at level ``L``, before discounts: the game's ``VaultUpgCost``.

    Level ``L`` costs ``L + (base + L) * scaling ** L``, times the upgrade's
    position multiplier; the discounts that follow are the player's own. None
    where the game gives the upgrade no position multiplier.
    """
    if one.cost_multiplier is None:
        return None
    rule = f"L + ({number(one.base_cost)} + L) * pow({number(one.cost_scaling)}, L)"
    multiplier = float(one.cost_multiplier)
    return check(rule if multiplier == 1 else f"({rule}) * {number(multiplier)}")


def total_cost(one: VaultUpgrade) -> float | None:
    """Every level's cost summed, before discounts: :func:`cost_formula` from 0 to the most."""
    formula = cost_formula(one)
    return total(formula, 0, int(one.max_level)) if formula else None


def upgrade_vault_data(source: Source, version: str) -> DataPage:
    """The Upgrade Vault's upgrades, and Glimbo's trades that raise them."""
    vault = source.repo(VaultUpgradeRepo).as_list
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": [
            {
                "name": said(one.name),
                "text": said(one.description),
                "text2": said(one.description_2) if one.description_2 is not None else "",
                "perLevel": one.value,
                "maxLevel": one.max_level,
                "requires": one.unlock_requirement,
                "baseCost": one.base_cost,
                "costScaling": one.cost_scaling,
                "costFormula": cost_formula(one),
                "totalCost": total_cost(one),
                "mastery": one.mastery,
                "extraLevels": one.extra_levels,
                "everyLevels": one.every_levels,
            }
            for one in source.repo(VaultUpgradeRepo).as_list
            if isinstance(one, VaultUpgrade)
        ],
        "glimbo": [
            {"item": source.item_name(one.item),
             "vault": said(vault[one.vault_upgrade].name) if one.vault_upgrade < len(vault) else None,
             "bogo": bool(one.vault_raise_boosted)}
            for one in source.repo(MineheadGlimboTradeRepo).as_list
        ],
    }
    return DataPage(
        title="Module:UpgradeVault/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="UpgradeVault-data.json",
    )
