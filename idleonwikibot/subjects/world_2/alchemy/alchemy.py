"""``Module:Alchemy/data.json``: the cauldrons, the Liquid Shop, the vials, the sigils and the Level Up Gift.

- **Bubbles** (`AlchemyBubbleRepo`, `ItemRepo`): each bubble of the Power, Quicc,
  High-IQ and Kazam cauldrons in the game's order, with its text, its growth
  (the game's function and two coefficients), and its materials: each one's
  kind, id, name where it is an item, and base quantity (the game's cost at
  level 0; ``CauldronCosts`` raises it by the bubble's level).
- **Charge** (`AlchemyRulesFacts`): what a cauldron's next bubble needs with
  0, 1, ... bubbles unlocked, as many as the longest cauldron has.
- **Shop** (`AlchemyBubbleRepo`, `AlchemyShopRewardFacts`, `ItemRepo`): each Liquid Shop
  purchase in the game's order (nine to a shop), its text, its base cost in
  each liquid and the growth per purchase (``CauldronCosts`` in shop mode:
  ``round(base * growth ** bought)``), and what it gives: an item and quantity,
  or each item of a random purchase and its chance.
- **Vials** (`AlchemyBubbleRepo`, `AlchemyVialRepo`, `ItemRepo`, `AlchemyRulesFacts`): each
  vial's text and growth, the item that finds it, the roll that item needs
  (``vial_dice - chance``) and the liquid it is upgraded with.
- **Vial levels** (`AlchemyVialLevelRepo`, `AlchemyRulesFacts`): what the upgrade to
  each level takes in the vial's item and its liquid.
- **Sigils** (`AlchemySigilRepo`): each sigil's text, and its charge needed and bonus
  at each of its five levels.
- **Gift** (`AlchemyLevelUpGiftFacts`, `ItemRepo`, `NpcRepo`, `SkillRepo`): the Level
  Up Gift's bands in the game's order, each with its items (name and type), its
  threshold and its conditions (a skill by name: the game counts the class as
  level 0 and skill ``i`` as ``i + 1``), and the item every gift adds while a
  quest is open.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.upgrade_caps import FIGURES
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import spaced, whole_or_float
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.skills.skill_repo import SkillRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.plumbing.bonus_index.bonus_cap_repo import BonusCapRepo
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_fill_facts import (
    AlchemyBubbleFillFacts,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    VIALS,
    AlchemyBubbleRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_level_up_gift_facts import (
    AlchemyLevelUpGiftFacts,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_rules import AlchemyRules
from idleonwikibot.repos.world_2.alchemy.alchemy_rules_facts import AlchemyShopRewardFacts
from idleonwikibot.repos.world_2.alchemy.alchemy_rules_facts_row import AlchemyRulesFacts
from idleonwikibot.repos.world_2.alchemy.alchemy_vial_level_repo import (
    AlchemyVialLevelRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_vial_repo import AlchemyVialRepo
from idleonwikibot.repos.world_2.alchemy.sigils.alchemy_sigil_repo import AlchemySigilRepo
from idleonwikibot.views.picture_index import PictureIndex

#: A gift band's own keys; the rest are its named conditions.
BAND_KEYS = {"below", "items", "pick", "per", "bands", "otherwise", "below_then"}


def item_name(items: ItemRepo, key: str) -> str:
    """An item's display name, or its id where the game has no such item."""
    item = items.get(key)
    return spaced(item.display_name) if item is not None else key


def item_type(items: ItemRepo, key: str) -> str | None:
    """The item's type as its tooltip names it (Premium Helmet, Time Candy)."""
    item = items.get(key)
    kind = getattr(item.specific, "type", None) if item is not None else None
    return str(kind) if kind else None


def cauldrons(source: Source) -> dict[str, list[dict[str, Any]]]:
    """Each cauldron's bubbles in the game's order.

    ``curve`` is the bonus the text's ``{`` stands for, from the bubble's
    scaling (absent where the scaling has no notation). ``dollar`` is the
    fixed words the screen writes at ``$``; ``dollarReadsSave`` marks a ``$``
    the screen fills from the player (HP, speed, the cauldrons' totals).
    """
    items = source.repo(ItemRepo)
    fills = {(one.cauldron, one.position): one for one in source.repo(AlchemyBubbleFillFacts).as_list}
    caps = source.repo(BonusCapRepo).of_rows(AlchemyBubbleRepo.__name__)
    bubbles = source.repo(AlchemyBubbleRepo)
    vials = [key for key, one in bubbles.items() if one.cauldron == bubbles.groups()[VIALS]]
    cauldrons = bubbles.groups()[:VIALS]
    found: dict[str, list[dict[str, Any]]] = {name: [] for name in cauldrons}
    for key, one in bubbles.items():
        if one.cauldron not in found:
            continue
        scaling = one.scaling
        materials = []
        for need in one.requirements:
            item = items.get(need.item) if need.kind.value == "Item" else None
            materials.append(
                {
                    "kind": need.kind.value,
                    "id": need.item,
                    "name": spaced(item.display_name) if item is not None else None,
                    "quantity": need.quantity,
                }
            )
        found[one.cauldron].append(
            {
                "number": one.index + 1,
                "name": spaced(one.name),
                "text": spaced(one.description),
                "x1": scaling.x1 if scaling is not None else None,
                "x2": scaling.x2 if scaling is not None else None,
                "func": scaling.func if scaling is not None else None,
                "materials": materials,
            }
        )
        row = found[one.cauldron][-1]
        if scaling is not None and scaling.x1 is not None and scaling.x2 is not None:
            drawn = fitted_curve(LevelCurve.of(scaling))
            if drawn is not None:
                row["curve"] = drawn
        fill = fills.get((cauldrons.index(one.cauldron), int(one.index)))
        if fill is not None:
            row.update({"dollar": fill.text} if fill.text is not None else {"dollarReadsSave": True})
        # The most its bonus counts for where the game uses it; a vial sharing it named.
        cap = caps.get(key)
        if cap is not None and all(other.key in vials for other in cap.sharing):
            row["cap"] = whole_or_float(figure(cap.counted, FIGURES))
            if cap.sharing:
                row["capSharedWithVial"] = True
    return found


def shop(source: Source) -> list[dict[str, Any]]:
    items = source.repo(ItemRepo)
    rewards = source.repo(AlchemyShopRewardFacts)
    rows = []
    for one in source.repo(AlchemyBubbleRepo).as_list:
        if one.cauldron != "Liquid Shop":
            continue
        row: dict[str, Any] = {
            "index": one.index,
            "name": spaced(one.name),
            "text": spaced(one.description),
            "costs": [{"liquid": int(need.item), "base": need.quantity} for need in one.requirements],
            "growth": one.cost_growth,
            "picture": PictureIndex.for_version(source.version).first_step("AlchemyLiquidShopCostRepo", one.index).file,
        }
        reward = rewards.get(str(one.index))
        if reward is not None and reward.steps:
            row["odds"] = [
                {"id": key, "name": item_name(items, key), "chance": chance} for key, chance in reward.odds()
            ]
        elif reward is not None and reward.item:
            row["gives"] = {"id": reward.item, "name": item_name(items, reward.item), "quantity": reward.quantity}
        rows.append(row)
    return rows


def vials(source: Source, dice: float | None) -> list[dict[str, Any]]:
    items = source.repo(ItemRepo)
    found = {one.index: one for one in source.repo(AlchemyVialRepo).as_list}
    rows = []
    for one in source.repo(AlchemyBubbleRepo).as_list:
        if one.cauldron != "Vials":
            continue
        vial = found.get(one.index)
        liquid = next((int(need.item) for need in one.requirements if need.kind.value == "Liquid"), None)
        scaling = one.scaling
        rows.append(
            {
                "index": one.index,
                "name": spaced(one.name),
                "text": spaced(one.description),
                "func": scaling.func if scaling is not None else None,
                "x1": scaling.x1 if scaling is not None else None,
                "x2": scaling.x2 if scaling is not None else None,
                "item": vial.item if vial is not None else None,
                "itemName": item_name(items, vial.item) if vial is not None else None,
                "score": round(dice - vial.chance) if vial is not None and dice is not None else None,
                "liquid": liquid,
            }
        )
    return rows


def vial_levels(source: Source, per_level: float | None, most: float | None) -> list[dict[str, Any]]:
    """Level 1 is the vial's finding; the upgrade to level ``L`` is priced at level ``L - 1``."""
    needs = {one.level: one.material_required for one in source.repo(AlchemyVialLevelRepo).as_list}
    if per_level is None or most is None:
        return []
    rows = []
    material = liquid = 0.0
    for level in range(1, int(most) + 1):
        step = needs.get(level - 1, 0) if level > 1 else 0
        cost = per_level * (level - 1)
        material, liquid = material + step, liquid + cost
        rows.append({"level": level, "material": step, "liquid": cost, "totalMaterial": material,
                     "totalLiquid": liquid})
    return rows


def sigils(source: Source) -> list[dict[str, Any]]:
    rows = []
    for one in source.repo(AlchemySigilRepo).as_list:
        rows.append(
            {
                "name": spaced(one.name),
                "text": spaced(one.desc),
                "costs": [one.unlock_cost, one.boost_cost, one.level2_cost, one.level3_cost, one.level4_cost],
                "bonuses": [one.unlock_bonus, one.boost_bonus, one.level2_bonus, one.level3_bonus, one.level4_bonus],
            }
        )
    return rows


def _band(items: ItemRepo, skills: list[str], band: dict[str, Any]) -> dict[str, Any]:
    when = {key: value for key, value in band.items() if key not in BAND_KEYS}
    if "skill" in when:
        # Lv0 counts the class as 0: its entry i is skill i - 1.
        at = int(when["skill"]) - 1
        when["skill"] = skills[at] if 0 <= at < len(skills) else when["skill"]
    row: dict[str, Any] = {
        "below": band.get("below"),
        "items": [{"id": key, "name": item_name(items, key), "type": item_type(items, key)}
                  for key in band.get("items", [])],
        "when": when,
    }
    for key in ("pick", "per", "below_then"):
        if key in band:
            row[key] = band[key]
    if "otherwise" in band:
        row["otherwise"] = [{"id": key, "name": item_name(items, key)} for key in band["otherwise"]]
    if "bands" in band:
        row["bands"] = [_band(items, skills, one) for one in band["bands"]]
    return row


def gift(source: Source) -> dict[str, Any] | None:
    found = source.repo(AlchemyRules).only(AlchemyLevelUpGiftFacts)
    if found is None:
        return None
    items = source.repo(ItemRepo)
    skills = [spaced(one.name) for one in source.repo(SkillRepo).as_list]
    quest = next(
        (one for npc in source.repo(NpcRepo).as_list for one in npc.quests if one.internal_name == found.while_quest),
        None,
    )
    return {
        "bands": [_band(items, skills, band.model_dump(exclude_none=True)) for band in found.bands],
        "quest": spaced(quest.name) if quest is not None and str(quest.name) else found.while_quest,
        "also": {"id": found.also, "name": item_name(items, found.also)},
    }


def _payload(source: Source, version: str) -> dict[str, Any]:
    """The cauldrons, the shop, the vials, the sigils and the gift."""
    rules = source.repo(AlchemyRules).only(AlchemyRulesFacts)
    bubbles = cauldrons(source)
    longest = max((len(rows) for rows in bubbles.values()), default=0)
    return {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "cauldrons": bubbles,
        "charge": [rules.requirement(unlocked) for unlocked in range(longest)] if rules is not None else [],
        "shop": shop(source),
        "vials": vials(source, rules.vial_dice if rules is not None else None),
        "vialLevels": vial_levels(source, rules.vial_liquid_per_level if rules is not None else None,
                                  rules.vial_max_level if rules is not None else None),
        "sigils": sigils(source),
        "gift": gift(source),
    }


class Alchemy(Subject):
    """``Module:Alchemy/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Alchemy`` draws them itself."""

    place = Place("Alchemy")

    shop = Table("_shop_rows", key="index", notes=False)
    vials = Table("_vials_rows", key="name", notes=False)
    vialLevels = Table("_vialLevels_rows", key="level", notes=False)  # noqa: N815 - the module's name for the table
    sigils = Table("_sigils_rows", key="name", notes=False)
    values = Table("_no_rows", key="key", notes=False, values="_page_values")

    built_by = _payload

    def _found(self) -> dict[str, Any]:
        return self._built

    def _shop_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["shop"])

    def _vials_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["vials"])

    def _vialLevels_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["vialLevels"])

    def _sigils_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["sigils"])

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _page_values(self) -> dict[str, Any]:
        found = self._found()
        return {name: found[name] for name in ("cauldrons", "charge", "gift")}

    def module_keys(self) -> dict[str, Any]:
        """The cauldrons and the vial levels, which Module:ItemUsedIn reads by those keys."""
        found = self._found()
        return {"cauldrons": found["cauldrons"], "vialLevels": found["vialLevels"]}
