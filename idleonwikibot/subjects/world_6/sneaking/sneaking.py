"""``Module:Sneaking/data.json``: Sneaking's floors, twins, upgrades, Jade Emporium and items.

- **Floors** (`SneakingFloorRepo`, `SneakingMasteryLootRepo`,
  `SneakingMasteryScalingFacts`): each floor's door, detection constant, coin and
  experience gain, its loot, the loot a Sneak Mastery rank adds to it, and the
  rule a rank rescales each figure by (``scaling``).
- **Twins** (`SneakingTwinRepo`): the floor each character's twin starts on and
  the untie count it needs.
- **Upgrades** (`SneakingUpgradeRepo`): the Ninja Knowledge upgrades, their text,
  amount per level and cost, the game's row number, the upgrade each needs, the
  Sneak Mastery rank that opens it and the Coral Reef level that opens it, and the cost of a level as a formula on ``L`` in the
  calculator gadget's language (``costFormula``): the game's ``JadeUpgCost``
  before the player's discounts, ``K × base × growth^L``, where ``K`` is
  ``10^⌊2 × (t − 15)⌋`` past row 16 (the game's row, which counts the unfinished row the
  repository leaves out), ``10^45`` at position 0 and 1 elsewhere.
- **Emporium** (`JadeEmporiumOrderRepo`, `JadeEmporiumUpgradeRepo`): the Jade Emporium's
  upgrades in the order the Emporium shows them, placeholders left out.
- **Items** (`SneakingItemRepo`): helmets, weapons and gloves, charms, gemstones,
  symbols (with the multiplier each puts on a slot's chance) and pristine charms, each with the floors that drop it and the chance on each; a
  drop a mastery rank adds carries the rank, and the class it needs on the
  account where it needs one.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.rule_formula import CostRead
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world6.sneaking_charm_rule import SNEAKING_CHARM_RULE
from idleonwikibot.facts.world7.table_rules import SNEAKING_COST
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_6.sneaking.sneaking_item import (
    SneakingCharm,
    SneakingGemstone,
    SneakingHandItem,
    SneakingHat,
    SneakingItem,
    SneakingPristineCharm,
    SneakingSymbol,
)
from idleonwikibot.models.world_6.sneaking.sneaking_upgrade import SneakingUpgrade
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import published
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.world_4.laboratory.lab_bonus_repo import LabBonusRepo
from idleonwikibot.repos.world_4.laboratory.lab_jewels.lab_jewel_repo import LabJewelRepo
from idleonwikibot.repos.world_5.gaming.msa_bonus_facts import MsaBonusFacts
from idleonwikibot.repos.world_6.sneaking.jade_emporium.emporium_unlock_facts import (
    EmporiumUnlockFacts,
)
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_order_repo import (
    JadeEmporiumOrderRepo,
)
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_upgrade import (
    JadeEmporiumUpgrade,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_floor_repo import SneakingFloorRepo
from idleonwikibot.repos.world_6.sneaking.sneaking_item_repo import SneakingItemRepo
from idleonwikibot.repos.world_6.sneaking.sneaking_mastery_loot_repo import (
    SneakingMasteryLootRepo,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_mastery_scaling_facts import (
    SneakingMasteryScalingFacts,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_twin_repo import SneakingTwinRepo
from idleonwikibot.repos.world_6.sneaking.sneaking_upgrade_repo import SneakingUpgradeRepo
from idleonwikibot.subjects.world_5.sailing.sailing import (
    COUNT_COLUMN,
    ISLAND_COUNTS,
    islands,
)

#: The data page's key for each floor figure.
FIGURE_KEYS = {
    "door_hp": "doorHp",
    "detection": "detection",
    "coins": "coins",
    "exp": "exp",
}


def _kind(item: SneakingItem | None) -> str:
    """The item's kind, as the tables group items."""
    return item.kind.value if item is not None else ""


def _drops(source: Source) -> dict[str, list[dict[str, Any]]]:
    """Each item id's floors (numbered from 1, as the game shows them) and chances."""
    out: dict[str, list[dict[str, Any]]] = {}
    for _key, floor in source.repo(SneakingFloorRepo).items():
        for loot in floor.loot:
            out.setdefault(loot.item, []).append(
                {"floor": floor.floor + 1, "chance": loot.chance}
            )
    for key, one in source.repo(SneakingMasteryLootRepo).items():
        drop: dict[str, Any] = {
            "floor": one.floor + 1,
            "chance": one.chance,
            "rank": one.rank,
        }
        if one.class_name is not None:
            drop["className"] = spaced(one.class_name).title()
        out.setdefault(key, []).append(drop)
    return out


def _floors(source: Source, gear: dict[str, SneakingItem]) -> list[dict[str, Any]]:
    """Each floor's figures, its loot, and the loot a mastery rank adds, in the game's order."""
    added: dict[int, list[dict[str, Any]]] = {}
    for key, one in source.repo(SneakingMasteryLootRepo).items():
        entry: dict[str, Any] = {
            "id": key,
            "name": spaced(one.item_name or key),
            "kind": _kind(gear.get(key)),
            "rank": one.rank,
        }
        if one.class_name is not None:
            entry["className"] = spaced(one.class_name).title()
        added.setdefault(one.floor, []).append(entry)
    return [
        {
            "floor": floor.floor + 1,
            "doorHp": floor.door_hp,
            "detection": floor.detection,
            "coins": floor.coins,
            "exp": floor.exp,
            "loot": [
                {
                    "id": loot.item,
                    "name": spaced(loot.item_name or loot.item),
                    "kind": _kind(gear.get(loot.item)),
                }
                for loot in floor.loot
            ],
            "mastery": added.get(floor.floor, []),
        }
        for _key, floor in source.repo(SneakingFloorRepo).items()
    ]


#: The `RANDOlist` entry holding the gemstones' labels.
GEM_LABELS = "ninja_upgrade_bonus_desc"

#: ``JadeUpgCost``, read with an upgrade's level as ``L``.
COST = CostRead(SNEAKING_COST, "JadeUpgCost", "Ninja[103][t]")

#: The discounts ``JadeUpgCost`` reads, at none.
NO_DISCOUNTS: dict[str, object] = {
    'Ninja("NLbonuses",0,0)': 0,
    'Ninja("NLbonuses",1,0)': 0,
    'Ninja("NLbonuses",18,0)': 0,
    'Ninja("NLbonuses",24,0)': 0,
    'Ninja("NLbonuses",25,0)': 0,
    'Ninja("NLbonuses",26,0)': 0,
    'Ninja("NinjaBonus",11,-1)': 0,
    'Ninja("GemstoneBonus",6,0)': 0,
    "TalentCalc(430)": 0,
    "DNSM.h.AlchBubbles.h.Y10": 0,
}


def cost_formula(source: Source, position: int, base: float, growth: float) -> str:
    """The cost of the upgrade at ``position``'s next level at level ``L``: ``JadeUpgCost``."""
    lists = {"h": {"NinjaUpg": {position: {7: base, 8: growth}}}}
    return COST.price(source, [position, 0], {**NO_DISCOUNTS, "CustomLists": lists}).formula


def _unlocks(source: Source, upgrade: int | None) -> dict[str, Any]:
    """What a Jade Emporium upgrade unlocks elsewhere (`EmporiumUnlockFacts`, `MsaBonusFacts`): the lab
    bonus it adds, the island whose artifact count it raises (and those artifacts), the jewels the
    spinner gives once it is owned, and the MSA bonus it turns on (per ten waves, counted from)."""
    if upgrade is None:
        return {}
    out: dict[str, Any] = {}
    found = source.repo(EmporiumUnlockFacts).by_key.get(str(upgrade))
    if found is not None and found.lab_bonus is not None:
        bonuses = source.repo(LabBonusRepo).as_list
        if 0 <= found.lab_bonus < len(bonuses):
            out["labBonus"] = spaced(bonuses[found.lab_bonus].name)
    if found is not None and found.set_list == ISLAND_COUNTS and found.set_at[1:] == [COUNT_COLUMN]:
        island = next((one for one in islands(source) if one["index"] == found.set_at[0]), None)
        if island is not None:
            out["island"] = spaced(island["name"])
            out["artifacts"] = [spaced(name) for name in island["artifacts"]]
    if found is not None and found.range_from is not None and found.range_to is not None:
        jewels = source.repo(LabJewelRepo).as_list
        out["jewels"] = [spaced(one.name) for one in jewels[found.range_from:found.range_to + 1]]
    msa = next((one for one in source.repo(MsaBonusFacts).as_list
                if one.gate == "emporium" and one.gate_index == upgrade), None)
    if msa is not None:
        out["msaPerTenWaves"] = msa.per_ten_waves
        if msa.waves_before:
            out["msaWavesFrom"] = msa.waves_before
    return out


def _opening(upgrade: SneakingUpgrade) -> dict[str, Any]:
    """What opens an upgrade: the upgrade whose first level it needs, the Sneak Mastery rank
    that gives it that prerequisite, and the Coral Reef coral level that opens it. The game's
    row number is carried because the table leaves the unfinished row out."""
    out: dict[str, Any] = {}
    if upgrade.position is not None:
        out["position"] = upgrade.position
    if upgrade.needs is not None:
        out["needs"] = spaced(upgrade.needs)
    if upgrade.mastery_rank is not None:
        out["masteryRank"] = upgrade.mastery_rank
    if upgrade.coral_level_required is not None:
        out["coralLevel"] = upgrade.coral_level_required
    return out


def _payload(source: Source, version: str) -> dict[str, Any]:
    """Sneaking's floors, twins, upgrades, Jade Emporium and items."""
    drops = _drops(source)
    upgrades = source.repo(JadeEmporiumUpgrade)
    jade = {spaced(one.name): spaced(one.bonus) for _key, one in upgrades.items()}
    jade_index = {spaced(one.name): at for at, (_key, one) in enumerate(upgrades.items())}
    shop = sorted(
        (slot for one in upgrades.as_list if (slot := upgrades.part(one, JadeEmporiumOrderRepo)) is not None),
        key=lambda slot: slot.position,
    )
    items = source.repo(SneakingItemRepo).items()
    gear = dict(items)
    rules = source.repo(published(SNEAKING_CHARM_RULE)).row()
    # The gemstones' labels, in the gemstones' order, as the collection draws them.
    rando = source.repo(RandoListRepo).by_key.get(GEM_LABELS)
    labels = list(rando.elements) if rando is not None else []
    return {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "floors": _floors(source, gear),
        # Floor i's figure at rank r: factor * value * list[base] ** r, in floor
        # order and in place; then the first floor is set to `first`.
        "scaling": {
            FIGURE_KEYS[str(one.figure)]: {
                "factor": one.factor,
                "base": one.base,
                "first": one.first_floor,
            }
            for one in source.repo(SneakingMasteryScalingFacts).as_list
            if one.figure in FIGURE_KEYS
        },
        "twins": [
            {"slot": one.slot, "startFloor": one.start_floor, "untie": one.untie_required}
            for _key, one in source.repo(SneakingTwinRepo).items()
        ],
        "upgrades": [
            {
                "name": spaced(one.name),
                "text": spaced(one.bonus),
                "perLevel": one.bonus_per_level,
                "costBase": one.cost_base,
                "costExponent": one.cost_exponent,
                "costFormula": cost_formula(
                    source,
                    one.position if one.position is not None else position,
                    float(one.cost_base),
                    float(one.cost_exponent),
                ),
                **_opening(one),
            }
            for position, (_key, one) in enumerate(source.repo(SneakingUpgradeRepo).items())
        ],
        "emporium": [
            {
                "name": spaced(slot.upgrade),
                "text": jade.get(spaced(slot.upgrade), ""),
                "price": slot.price,
                **_unlocks(source, jade_index.get(spaced(slot.upgrade))),
            }
            for slot in shop
        ],
        "hats": [
            {"id": key, "name": spaced(one.name), "drops": drops.get(key, [])}
            for key, one in items
            if isinstance(one, SneakingHat)
        ],
        "hands": [
            {
                "id": key,
                "name": spaced(one.name),
                "hand": one.hand_kind,
                "base": one.base_value,
                "drops": drops.get(key, []),
            }
            for key, one in items
            if isinstance(one, SneakingHandItem)
        ],
        "charms": [
            {
                "id": key,
                "name": spaced(one.name),
                "text": spaced(one.bonus),
                "base": one.base_value,
                "growth": one.growth,
                # From level 0 to its limit, by the game's ItemStat.
                "low": min(one.base_value, one.growth) if rules else None,
                "high": 2 * one.growth if rules else None,
                **({"curve": drawn} if one.bonus_curve is not None
                   and (drawn := fitted_curve(one.bonus_curve)) is not None else {}),
                "drops": drops.get(key, []),
            }
            for key, one in items
            if isinstance(one, SneakingCharm)
        ],
        "gems": [
            {
                "id": key,
                "name": spaced(one.name),
                "base": one.base_value,
                "scale": one.scale,
                "half": rules.gem_half if rules else None,
                **({"curve": {**drawn, "counter": "gem"}}
                   if one.bonus_curve is not None and (drawn := fitted_curve(one.bonus_curve)) is not None else {}),
                "text": spaced(labels[at]) if at < len(labels) else None,
                "drops": drops.get(key, []),
            }
            for at, (key, one) in enumerate((k, o) for k, o in items if isinstance(o, SneakingGemstone))
        ],
        "symbols": [
            # The model keeps the column as the game writes it (a string); the chance is a number.
            {"id": key, "name": spaced(one.name), "chance": float(one.chance_multiplier)}
            for key, one in items
            if isinstance(one, SneakingSymbol)
        ],
        "pristine": [
            {
                "id": key,
                "name": spaced(one.name),
                "text": spaced(one.bonus),
                "value": one.bonus_value,
            }
            for key, one in items
            if isinstance(one, SneakingPristineCharm)
        ],
    }


class Sneaking(Subject):
    """``Module:Sneaking/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Sneaking`` draws them itself."""

    place = Place("Sneaking")

    floors = Table("_floors_rows", key="floor", notes=False)
    twins = Table("_twins_rows", key="slot", notes=False)
    upgrades = Table("_upgrades_rows", key="name", notes=False)
    emporium = Table("_emporium_rows", key="name", notes=False)
    hats = Table("_hats_rows", key="name", notes=False)
    hands = Table("_hands_rows", key="name", notes=False)
    charms = Table("_charms_rows", key="name", notes=False)
    gems = Table("_gems_rows", key="name", notes=False)
    symbols = Table("_symbols_rows", key="name", notes=False)
    pristine = Table("_pristine_rows", key="name", notes=False)
    values = Table("_no_rows", key="key", notes=False, values="_page_values")

    built_by = _payload

    def _found(self) -> dict[str, Any]:
        return self._built

    def _floors_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["floors"])

    def _twins_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["twins"])

    def _upgrades_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["upgrades"])

    def _emporium_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["emporium"])

    def _hats_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["hats"])

    def _hands_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["hands"])

    def _charms_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["charms"])

    def _gems_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["gems"])

    def _symbols_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["symbols"])

    def _pristine_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["pristine"])

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _page_values(self) -> dict[str, Any]:
        found = self._found()
        return {name: found[name] for name in ("scaling",)}
