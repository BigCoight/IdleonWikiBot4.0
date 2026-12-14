"""``Module:ItemExtras/data.json``: the kind-specific blocks of each item."""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.card_rolls import rolls_in_words
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_chance_repo import CardChanceRepo
from idleonwikibot.repos.items.equipment_sets.equipment_set_member_repo import (
    EquipmentSetMemberRepo,
)
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.items.item_source_repo import ItemSourceRepo
from idleonwikibot.subjects._core.shared import item_field
from idleonwikibot.subjects.items.item_source import published_name
from idleonwikibot.views.card_rolls import card_rolls

#: The place this page is filed under: ``places.toml``'s system.
PLACE = Place("Items")


def _drop_source(source: Source, item: str) -> tuple[float | None, str]:
    """A card's chance (`CardChanceRepo`) and, where it is not the card's own monster, the name that
    source's row carries in the item's sources list."""
    chance = source.repo(CardChanceRepo).get(item)
    if chance is None:
        return None, ""
    value = None if chance.chance is None else float(chance.chance)
    if not chance.kind:
        return value, ""
    found = source.repo(ItemSourceRepo).get(item)
    for one in found.sources if found is not None else []:
        if one.kind.value == chance.kind and (one.kind == SourceKind.Dungeon or one.reference == chance.source):
            return value, published_name(source, item, one)
    return value, ""


def item_extras_data(source: Source, version: str) -> DataPage:
    """The kind-specific blocks, which Cargo cannot hold on the item itself.

    Seven tables from one page. Each is an object hanging off an item -- a
    card's own row, a stamp's curve, a statue's bonus, a fishing toolkit, a
    golden food, a set membership, a trap box's tiers -- and **Cargo has no
    nesting**, so an object becomes a table rather than forty more columns on
    `ItemData` that are empty on nine rows in ten.

    **What duplicates something already published is left out**, checked rather
    than assumed: a card's `displayName`, a toolkit's `name` and `displayName`
    and a trap box's `displayName` are all `ItemData.Name`, and a set's `item`
    is the row's own key. Dropping the trap box's name leaves that block with
    nothing but its tiers, which is why there is no `TrapBoxes` table.

    **A constant is not a column.** A stamp's material carries
    ``quantity: -1`` on all 128 and ``kind: Item`` on all 128 -- the real cost
    is in `materialCostBase` and `materialCostGrowth`, and -1 is the sentinel
    saying so. Only the material's item is worth publishing.
    """
    sets: list[dict[str, Any]] = []
    cards: list[dict[str, Any]] = []
    stamps: list[dict[str, Any]] = []
    statues: list[dict[str, Any]] = []
    toolkits: list[dict[str, Any]] = []
    foods: list[dict[str, Any]] = []
    tiers: list[dict[str, Any]] = []

    for item, one in source.repo(ItemRepo).items():
        said = one.model_dump(by_alias=True)
        held = said.get("specific") or {}

        # Every membership, not the item's first: `EquipmentSetMemberRepo` is keyed by set
        # and item together because two items are in more than one set, and the
        # row on `Item` carries only the first of them.
        for joined in source.repo(EquipmentSetMemberRepo).for_item(item):
            membership = joined.model_dump(by_alias=True)
            row: dict[str, Any] = {"item": item}
            for field in ("setName", "slot", "members", "toolsNeeded",
                          "weaponsNeeded", "bonus", "effect"):
                row.update(item_field(field, membership.get(field)))
            sets.append(row)

        card = held.get("cardData")
        if isinstance(card, dict):
            row = {"item": item}
            row.update(item_field("cardId", card.get("id")))
            for field in ("monster", "tierRequirement", "effect", "bonus",
                          "category", "order"):
                row.update(item_field(field, card.get(field)))
            chance, named = _drop_source(source, item)
            row.update(item_field("dropChance", chance))
            row.update(item_field("dropSource", named))
            row.update(item_field("dropFormula", rolls_in_words(card_rolls(source.loader, item))))
            cards.append(row)

        stamp = held.get("stampData")
        if isinstance(stamp, dict):
            row = {"item": item}
            row.update(item_field("itemId", held.get("itemId")))
            # The item's own `bonus` is the sentence a reader sees -- "+{ Base
            # Damage" -- and the block's `effect` is the game's code for it,
            # "BaseDmg". Two different things, so two columns.
            row.update(item_field("effectText", held.get("bonus")))
            row.update(item_field("effectCode", stamp.get("effect")))
            scaling = stamp.get("scaling") or {}
            for field, column in (("func", "scalingFunc"), ("x1", "scalingX1"),
                                  ("x2", "scalingX2")):
                row.update(item_field(column, scaling.get(field)))
            material = stamp.get("material") or {}
            row.update(item_field("materialItem", material.get("item")))
            for field in ("materialCostBase", "materialCostGrowth",
                          "coinCostBase", "coinCostGrowth", "upgradeInterval",
                          "materialTextOffset", "overlevelSkill", "upgradeText"):
                row.update(item_field(field, stamp.get(field)))
            stamps.append(row)

        statue = held.get("statueData")
        if isinstance(statue, dict):
            row = {"item": item}
            row.update(item_field("statueName", statue.get("name")))
            for field, column in (("effect", "effect"),
                                  ("bonus", "bonusPerLevel"), ("dk", "dk")):
                row.update(item_field(column, statue.get(field)))
            statues.append(row)

        toolkit = held.get("fishingToolkit")
        if isinstance(toolkit, dict):
            row = {"item": item}
            for field in ("fishingExp", "fishingPower", "fishingSpeed",
                          "depth1", "depth2", "depth3", "depth4"):
                row.update(item_field(field, toolkit.get(field)))
            toolkits.append(row)

        food = held.get("goldenFoodData")
        if isinstance(food, dict):
            row = {"item": item}
            for field in ("effect", "amount"):
                row.update(item_field(field, food.get(field)))
            foods.append(row)

        box = held.get("trapBox")
        if isinstance(box, dict):
            for at, tier in enumerate(box.get("times") or [], start=1):
                row = {"item": item, "ordering": at}
                for field in ("time", "qtyX", "expX", "shinyX"):
                    row.update(item_field(field, tier.get(field)))
                tiers.append(row)

    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "sets": len(sets),
            "cards": len(cards),
            "stamps": len(stamps),
            "statues": len(statues),
            "toolkits": len(toolkits),
            "goldenFoods": len(foods),
            "trapBoxTiers": len(tiers),
        },
        "sets": sets,
        "cards": cards,
        "stamps": stamps,
        "statues": statues,
        "toolkits": toolkits,
        "goldenFoods": foods,
        "trapBoxTiers": tiers,
    }
    return DataPage(
        title="Module:ItemExtras/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="ItemExtras-data.json",
    )
