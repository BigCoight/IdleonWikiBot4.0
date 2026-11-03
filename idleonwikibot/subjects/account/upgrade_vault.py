"""``Module:UpgradeVault/data.json``: the Upgrade Vault's upgrades.

- **Upgrades** (`VaultUpgradeRepo`): each upgrade in the game's order, with its
  two lines of text, amount per level, highest level, the upgrades it needs
  bought first, its base cost and cost growth per level, the cost of a level as
  a formula on ``L`` (``costFormula``, in the calculator gadget's language) and
  the total cost summed from it, and from the game's code the Vault Mastery
  that boosts it, any extra levels its bonus has, and the hint its screen
  writes under it when tapped (``hints``: one, or one per class), and a
  generated note where the code's effect differs from the text
  (``effect_note``, :func:`core.bonuses.text_effect.vault_reads`).
  ``raised_by`` lists what can raise its max level past its own: Glimbo's
  trades (with what boosts each trade), the bundle and the Event Shop item of
  ``VaultUpgMaxLV_most``, each with the levels it adds.
- **Glimbo** (`MineheadGlimboTradeRepo`): each of Glimbo's trades: the item it
  takes, the vault upgrade whose most levels it raises, whether that raise is
  doubled by the Glimbo VIP Pass (``bogo``), and the materials the next trade
  takes after ``L`` trades, before discounts (``cost_formula``, the game's
  ``Glimbo_Cost``).

Each upgrade's row is highlighted in the colour of the Vault Mastery that
boosts it.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.cost_formula import level_plus, total
from idleonwikibot.core.wiki.effect_notes import vault_notes
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.rule_formula import CostRead
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world_7.minehead.glimbo_cost_rule import GLIMBO_COST
from idleonwikibot.models._core.max_level_rules import VaultMax, VaultMost
from idleonwikibot.models._core.tiered_upgrade import VaultUpgrade
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.account.upgrade_vault.vault_most_upgrade_repo import (
    VaultMostUpgradeRepo,
)
from idleonwikibot.repos.account.upgrade_vault.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.rules.max_level_rules_facts import MaxLevelRulesFacts
from idleonwikibot.repos.plumbing.rules.vault_most_facts import VaultMostFacts
from idleonwikibot.repos.world_7.minehead.minehead_glimbo_trade_repo import (
    MineheadGlimboTradeRepo,
)
from idleonwikibot.subjects._core.bonus_shown import FeedShown
from idleonwikibot.views.plumbing.bonus_index import index as bonus_views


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
    """Every level's cost summed, before discounts: :func:`cost_formula` from 0 to its own most."""
    formula = cost_formula(one)
    return total(formula, 0, int(one.max_level)) if formula else None


#: Mining Payday's running total, the bonus times the power of ten of ores mined, as the table says it.
PAYDAY_TOTAL = ("(Total:+^%)", "(+^% per POW 10 ores mined)")


def _without_saved(line: str) -> str:
    """The second line without the player's running totals (Total Bonus: +$%, ~x,
    Current Target: &), which only a save can fill."""
    line = re.sub(r"\s*[Tt]otal[^$~]*[$~].*$", "", line, flags=re.S)
    return "" if re.search(r"[$~&]", line) else line


def _extras(one: VaultUpgrade) -> str | None:
    """The bonus past the plain amount per level: more per level past some levels,
    and a multiplier every so many levels."""
    parts = [f"+{figure(more)} more per level past level {figure(past)}" for more, past in one.extra_levels or []]
    if one.every_levels:
        every, divisor = one.every_levels
        parts.append(f"times (1 + {figure(1 / divisor)} for every {figure(every)} levels)")
    return ", ".join(parts) or None


#: The rule that raises a vault upgrade's max level (``Summoning("VaultUpgMaxLV")``).
VAULT_MAX = "Summoning.VaultUpgMaxLV"


def _vault_rule(source: Source) -> VaultMax | None:
    rules = source.repo(MaxLevelRulesFacts).row()
    return rules.vault if rules is not None else None


def _most_rule(source: Source) -> VaultMost | None:
    return source.repo(VaultMostFacts).row()


def _most_upgrades(source: Source) -> set[int]:
    """The upgrades ``VaultUpgMaxLV_most``'s Event Shop item raises: none on a build without the rule."""
    if _most_rule(source) is None:
        return set()
    return {one.upgrade for one in source.repo(VaultMostUpgradeRepo).as_list}


def _traded(source: Source) -> dict[int, bool]:
    """Each upgrade Glimbo trades for, and whether its trades are boosted."""
    return {one.vault_upgrade: bool(one.vault_raise_boosted) for one in source.repo(MineheadGlimboTradeRepo).as_list}


def _bundle_name(source: Source, rule: VaultMax) -> str:
    """The bundle that raises vault max levels, by the companion it gives, else the game's bundle key."""
    bundle = next((one for one in source.repo(CompanionRepo).as_list if one.bundle == rule.bundle), None)
    return f"{bundle.display_name} bundle" if bundle else rule.bundle


def _bundled(rule: VaultMax, traded: bool, own: int) -> bool:
    """Whether the bundle raises an upgrade: every one Glimbo trades for, and any other whose own
    max reaches the rule's least."""
    return traded or own >= rule.least


def _raised_max(source: Source, at: int, own: int) -> int | None:
    """An upgrade's max level with every source at its most: None for one Glimbo trades for
    (trades have no most); else its own, the bundle's levels where its own reaches the rule's
    least, and the Event Shop item's where ``VaultUpgMaxLV_most`` lists it."""
    rule = _vault_rule(source)
    if rule is None:
        return own
    if at in _traded(source):
        return None
    most = _most_rule(source)
    shop = most.adds if most is not None and at in _most_upgrades(source) else 0
    return own + (rule.bundle_adds if _bundled(rule, False, own) else 0) + shop


def _shop_item(term: str) -> int | None:
    """The Event Shop item a stat term reads (``Summoning('EventShopOwned', 65, 0)``), else None."""
    found = re.search(r"EventShopOwned['\"],\s*(\d+)", term)
    return int(found.group(1)) if found else None


#: ``Glimbo_Cost``, read with a trade's count made as ``L``.
GLIMBO_COST_READ = CostRead(GLIMBO_COST, "Glimbo_Cost", "Research[12][t]")

#: The discounts ``Glimbo_Cost`` multiplies by, at none: the Glimbo Coupon and a companion's.
NO_GLIMBO_DISCOUNTS: dict[str, object] = {'Summoning("EventShopOwned",38,0)': 0, "Companions(57)": 0}


def glimbo_cost(source: Source, index: int, growth: float) -> str:
    """The materials the next trade of ``index`` takes after ``L`` trades, before discounts."""
    row = {"h": {"Research": {28: {index: growth}}}}
    return GLIMBO_COST_READ.price(source, [index, 0], {**NO_GLIMBO_DISCOUNTS, "CustomLists": row}).formula


class UpgradeVault(Subject):
    """The Upgrade Vault's upgrades, and Glimbo's trades that raise them."""

    place = Place("Upgrade Vault")

    upgrades = Table("upgrade_rows", key="name", files={"upgrade_file": "Upgrade_Vault_{shown}.png"})
    glimbo = Table("glimbo_rows", key="item")
    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def max_level_values(self) -> dict[str, Any]:
        """What raises a vault upgrade's max level past its own: the bundle, Glimbo's trades and
        what multiplies them, and the upgrades none of it reaches."""
        rule = _vault_rule(self.source)
        if rule is None:
            return {}
        sources: list[dict[str, Any]] = [{
            "name": _bundle_name(self.source, rule), "system": "Gem Shop", "page": "Gem Shop",
            "fixed": rule.bundle_adds, "most": rule.bundle_adds,
        }, {"name": "Glimbo's trades", "system": "Upgrade Vault", "page": "Upgrade Vault",
            "perLevel": 1, "per": "trade", "most": None}]
        most = _most_rule(self.source)
        for term, entry in self._boosters().items():
            shown = {key: entry[key] for key in ("name", "system", "page", "text", "picture") if entry.get(key)}
            if most is not None and _shop_item(term) == most.shop:
                # VaultUpgMaxLV_most: a fixed amount to the upgrades its list names, Glimbo or not.
                sources.append(shown | {"fixed": most.adds, "most": most.adds})
                continue
            # The grid square is read by its level (Grid_Bonus with 1): one more a boosted trade per level.
            per = "boosted trade per square level" if term.startswith("ResearchStuff") else "boosted trade"
            sources.append(shown | {"perLevel": 1, "per": per, "most": None})
        vault = [one for one in self.source.repo(VaultUpgradeRepo).as_list if isinstance(one, VaultUpgrade)]
        glimbo, listed = _traded(self.source), _most_upgrades(self.source)
        return {"vault": {
            "base": None, "adds": None, "most": None, "sources": sources,
            "exemptNames": [spaced(one.name) for at, one in enumerate(vault)
                            if at not in glimbo and at not in listed and int(one.max_level) < rule.least],
        }}

    def _boosters(self) -> dict[str, dict[str, Json]]:
        """Each term of ``VaultUpgMaxLV`` as the bonus flow names it, by the term."""
        feeds = self.source.repo(bonus_views.StatFeeds).of_stat(VAULT_MAX)
        return {one.term: FeedShown.of(one.bonus, self.source, name=one.name, item=one.item).published(self.source.item_name) for one in feeds}

    def _raised_by(self, at: int, own: int) -> list[dict[str, Any]] | None:
        """What can raise one upgrade's max level past its own, each with the levels it adds:
        Glimbo's trades (and what boosts a boosted one), the bundle, the Event Shop item of
        ``VaultUpgMaxLV_most``. None where nothing does."""
        rule = _vault_rule(self.source)
        if rule is None:
            return None
        most, traded, boosters = _most_rule(self.source), _traded(self.source), self._boosters()
        out: list[dict[str, Any]] = []
        if at in traded:
            more = [{"name": entry["name"], "page": entry.get("page")} for term, entry in boosters.items()
                    if most is None or _shop_item(term) != most.shop]
            out.append({"name": "Glimbo's trades", "page": "Glimbo's Swap Meet", "adds": 1, "per": "trade",
                        "with": more if traded[at] else None})
        if _bundled(rule, at in traded, own):
            out.append({"name": _bundle_name(self.source, rule), "page": "Gem Shop",
                        "adds": rule.bundle_adds})
        if most is not None and at in _most_upgrades(self.source):
            item = next((entry for term, entry in boosters.items() if _shop_item(term) == most.shop), None)
            out.append({"name": item["name"] if item else f"Event Shop {most.shop}",
                        "page": item.get("page") if item else "Event Shop", "adds": most.adds})
        return out or None

    def upgrade_rows(self) -> list[dict[str, Any]]:
        out = []
        upgrades = self.source.repo(VaultUpgradeRepo).as_list
        notes = vault_notes(upgrades, self.source.repo(StatBonusRepo).as_list)
        for at, one in enumerate(upgrades):
            if not isinstance(one, VaultUpgrade):
                continue
            name = spaced(one.name)
            second = _without_saved(spaced(one.description_2) if one.description_2 is not None else "")
            most = _raised_max(self.source, at, int(one.max_level))
            formula = cost_formula(one)
            summed = None if most is None or not formula else total(formula, 0, most)
            out.append({
                # A name ending in $ has the player's count drawn in its place (- 1M ores mined).
                "name": name, "shown": name.replace("$", "").strip(),
                "text": spaced(one.description).replace(*PAYDAY_TOTAL),
                "second": second if re.search(r"[A-Za-z0-9]", second) else None,
                "per_level": one.value, "extras": _extras(one), "max_level": most, "own_max_level": one.max_level,
                "cost_formula": cost_formula(one), "base_cost": one.base_cost, "cost_scaling": one.cost_scaling,
                "total_cost": summed,
                "raised_by": self._raised_by(at, int(one.max_level)),
                "requires": one.unlock_requirement or None, "mastery": one.mastery,
                "hints": [spaced(hint) for hint in one.hints] if one.hints else None,
                "effect_note": notes[at],
            })
        return out

    def glimbo_rows(self) -> list[dict[str, Any]]:
        """Glimbo's trades: the material each takes, the vault upgrade it raises, and
        whether the Glimbo VIP Pass doubles that raise (the BOGO offer)."""
        return [{**one, "bogo": "Yes" if one["bogo"] else "No"} for one in _glimbo(self.source)]


def _glimbo(source: Source) -> list[dict[str, Any]]:
    vault = source.repo(VaultUpgradeRepo).as_list
    out = []
    for one in source.repo(MineheadGlimboTradeRepo).as_list:
        formula = glimbo_cost(source, int(one.index), float(one.cost_growth))
        out.append({
            "item": source.item_name(one.item),
            "vault": spaced(vault[one.vault_upgrade].name) if one.vault_upgrade < len(vault) else None,
            "bogo": bool(one.vault_raise_boosted),
            "cost_growth": one.cost_growth, "cost_formula": formula,
        })
    return out
