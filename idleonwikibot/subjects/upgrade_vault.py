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

Each upgrade's row is highlighted in the colour of the Vault Mastery that
boosts it. The keys the unconverted ``Module:UpgradeVault`` reads (upgrades,
glimbo) are published beside the declared tables until nothing reads them.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.cost_formula import level_plus, total
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Highlight, Subject, Table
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


#: A row's highlight: the Vault Mastery that boosts it, by that Mastery's
#: position, as the Mastery's own text names its colour.
HIGHLIGHT = {
    32: " style='background-color: rgba(76, 222, 255, 0.25)'",
    61: " style='background-color: rgba(120, 222, 115, 0.25)'",
    89: " style='background-color: rgba(222, 125, 115, 0.25)'",
}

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


def _fill() -> dict[str, Any]:
    """The marks of an upgrade's text: { and ^ the bonus, } it as a multiplier, $
    Major Discount's cut (costs divided by 1 + the bonus / 100)."""
    return {
        "{": col.per_level(field="per_level"),
        "^": col.per_level(field="per_level"),
        "}": col.per_level(field="per_level", scale=0.01, before="(1 + ", after=")"),
        "$": col.per_level(field="per_level", before="100 × (1 − 1 ÷ (1 + ", after=" ÷ 100))"),
    }


class UpgradeVault(Subject):
    """The Upgrade Vault's upgrades, and Glimbo's trades that raise them."""

    upgrades = Table(
        "upgrade_rows", key="name", caption="Upgrade Vault Bonuses", max_level="max_level",
        highlight=Highlight("mastery", HIGHLIGHT),
        columns=[
            col.picture("Upgrade", file="Upgrade_Vault_{shown}.png", id="upgrade", name="shown", sep="<br><h6>"),
            col.text("Bonus", "text", id="bonus", fill=_fill(),
                     then=[col.text(field="second", fill=_fill(), before=" ")],
                     under=[col.plain(field="extras", small=True),
                            col.amount(field="max_level", before="'''Max Level:''' ")]),
            # Typed a level, the cost shows as the game prices it there: the
            # formula, in coins, before the player's discounts.
            col.costs("Cost", id="cost", formula="cost_formula", max="max_level", format="coins",
                      note="Before discounts.", today=col.coins(
                          field="base_cost", format="%.10g", before="'''Base Cost:''' ", then=[
                              col.number(field="cost_scaling", format="%.10g", before="<br>'''Increment:''' ",
                                         after="x"),
                              col.coins(field="total_cost", format="%.0f", before="<br>'''Total Cost:''' "),
                          ])),
            col.amount("Upgrades Required", "requires", empty="Initially"),
            col.note("Notes"),
        ],
    )
    glimbo = Table(
        "glimbo_rows", key="item", caption="Glimbo's Swap Meet",
        columns=[
            col.template("Material Required", "Icons", "{item}", id="material", text="{item}"),
            col.template("Vault Upgrade", "Icons", "Upgrade Vault {vault}", id="vault", field="vault", empty="",
                         text="{vault}"),
            col.plain("Glimbo BOGO Offer", "bogo", cell='style="text-align:center"'),
        ],
    )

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
            })
        return out

    def glimbo_rows(self) -> list[dict[str, Any]]:
        """Glimbo's trades: the material each takes, the vault upgrade it raises, and
        whether the Glimbo VIP Pass doubles that raise (the BOGO offer)."""
        return [{**one, "bogo": "Yes" if one["bogo"] else "No"} for one in _glimbo(self.source)]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:UpgradeVault`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        return {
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
            "glimbo": _glimbo(source),
        }


def _glimbo(source: Source) -> list[dict[str, Any]]:
    vault = source.repo(VaultUpgradeRepo).as_list
    return [
        {"item": source.item_name(one.item),
         "vault": said(vault[one.vault_upgrade].name) if one.vault_upgrade < len(vault) else None,
         "bogo": bool(one.vault_raise_boosted)}
        for one in source.repo(MineheadGlimboTradeRepo).as_list
    ]
