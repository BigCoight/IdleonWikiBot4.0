"""``Module:UpgradeVault/data.json``: the Upgrade Vault's upgrades.

- **Upgrades** (`VaultUpgradeRepo`): each upgrade in the game's order, with its
  two lines of text, amount per level, highest level, the upgrades it needs
  bought first, its base cost and cost growth per level, the cost of a level as
  a formula on ``L`` (``costFormula``, in the calculator gadget's language) and
  the total cost summed from it, and from the game's code the Vault Mastery
  that boosts it, any extra levels its bonus has, and the hint its screen
  writes under it when tapped (``hints``: one, or one per class).
- **Glimbo** (`MineheadGlimboTradeRepo`): each of Glimbo's trades: the item it
  takes, the vault upgrade whose most levels it raises, and whether that raise
  is doubled by the Glimbo VIP Pass (``bogo``).

Each upgrade's row is highlighted in the colour of the Vault Mastery that
boosts it.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki.cost_formula import level_plus, total
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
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
    return level_plus(float(one.base_cost), float(one.cost_scaling), float(one.cost_multiplier))


def total_cost(one: VaultUpgrade) -> float | None:
    """Every level's cost summed, before discounts: :func:`cost_formula` from 0 to the most."""
    formula = cost_formula(one)
    return total(formula, 0, int(one.max_level)) if formula else None


#: Mining Payday's running total, the bonus times the power of ten of ores mined, as the table says it.
PAYDAY_TOTAL = ("(Total:+^%)", "(+^% per POW 10 ores mined)")


def _without_saved(line: str) -> str:
    """The second line without the player's running totals (Total Bonus: +$%, ~x,
    Current Target: &), which only a save can fill."""
    line = re.sub(r"\s*[Tt]otal[^$~]*[$~].*$", "", line, flags=re.S)
    return "" if re.search(r"[$~&]", line) else line


def _figure(value: float) -> str:
    return f"{value:.10g}"


def _extras(one: VaultUpgrade) -> str | None:
    """The bonus past the plain amount per level: more per level past some levels,
    and a multiplier every so many levels."""
    parts = [f"+{_figure(more)} more per level past level {_figure(past)}" for more, past in one.extra_levels or []]
    if one.every_levels:
        every, divisor = one.every_levels
        parts.append(f"times (1 + {_figure(1 / divisor)} for every {_figure(every)} levels)")
    return ", ".join(parts) or None


class UpgradeVault(Subject):
    """The Upgrade Vault's upgrades, and Glimbo's trades that raise them."""

    upgrades = Table("upgrade_rows", key="name", files={"upgrade_file": "Upgrade_Vault_{shown}.png"})
    glimbo = Table("glimbo_rows", key="item")

    def upgrade_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in self.source.repo(VaultUpgradeRepo).as_list:
            if not isinstance(one, VaultUpgrade):
                continue
            name = said(one.name)
            second = _without_saved(said(one.description_2) if one.description_2 is not None else "")
            total = total_cost(one)
            out.append({
                # A name ending in $ has the player's count drawn in its place (- 1M ores mined).
                "name": name, "shown": name.replace("$", "").strip(),
                "text": said(one.description).replace(*PAYDAY_TOTAL),
                "second": second if re.search(r"[A-Za-z0-9]", second) else None,
                "per_level": one.value, "extras": _extras(one), "max_level": one.max_level,
                "cost_formula": cost_formula(one), "base_cost": one.base_cost, "cost_scaling": one.cost_scaling,
                "total_cost": total,
                "requires": one.unlock_requirement or None, "mastery": one.mastery,
                "hints": [said(hint) for hint in one.hints] if one.hints else None,
            })
        return out

    def glimbo_rows(self) -> list[dict[str, Any]]:
        """Glimbo's trades: the material each takes, the vault upgrade it raises, and
        whether the Glimbo VIP Pass doubles that raise (the BOGO offer)."""
        return [{**one, "bogo": "Yes" if one["bogo"] else "No"} for one in _glimbo(self.source)]


def _glimbo(source: Source) -> list[dict[str, Any]]:
    vault = source.repo(VaultUpgradeRepo).as_list
    return [
        {"item": source.item_name(one.item),
         "vault": said(vault[one.vault_upgrade].name) if one.vault_upgrade < len(vault) else None,
         "bogo": bool(one.vault_raise_boosted)}
        for one in source.repo(MineheadGlimboTradeRepo).as_list
    ]
