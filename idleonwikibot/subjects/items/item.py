"""``Module:Item/data.json``: every item, the spine the other item tables join to."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any

from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.item import misc_2_shown
from idleonwikibot.core.wiki.picture_index import PictureIndex
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.items.specific_item_repo import SpecificItemRepo
from idleonwikibot.subjects._core.shared import item_field, name_key

#: The place this page is filed under: ``places.toml``'s system.
PLACE = Place("Items")

#: The scalar fields an item's kind-specific block can hold, in the order the
#: declaration lists them. **Only scalars**: Cargo has no nesting, so the seven
#: blocks that are objects -- `cardData`, `stampData`, `statueData`,
#: `fishingToolkit`, `goldenFoodData`, `trapBox`, and the set on the item itself
#: -- become tables of their own rather than forty more mostly-empty columns.
#:
#: `dropChance`, `itemId` and `bonus` are absent for the same reason one level
#: down: each is carried by kinds that have a table, so each belongs to that
#: table. `bonus` is the one that shows why -- it is on stamps and statues and
#: nothing else, so a column here would hold two different quantities under one
#: name.
ITEM_FIELDS: tuple[str, ...] = (
    "Type",
    "typeGen",
    "kind",
    "craftCategory",
    "description",
    "sellPrice",
    "itemClass",
    "level",
    "levelReqToCraft",
    "levelReqToEquip",
    "weaponPower",
    "defence",
    "strength",
    "agility",
    "wisdom",
    "luck",
    "speed",
    "reach",
    "upgradeSlotsLeft",
    "maxCharge",
    "skill",
    "skillPower",
    "family",
    "rarity",
    "tier",
    "order",
    "misc1",
    "misc2",
)


#: What an item named from a Spelunking haul keeps of the item table's filler row: not
#: its type or description, which are the template's ("Sail Treasure"), not the item's.
FILLER_ROW_FIELDS = frozenset({"Type", "description"})

def item_data(source: Source, version: str) -> DataPage:
    """Every item the game defines, as the spine the other item tables join to.

    **`name` is asked of the renderer, not read off the row.** What the wiki
    calls a thing is the renderer's answer -- `Goldfish (Dungeon)` for the
    dungeon copy where the game says `Goldfish` for both -- and a page taking
    the repository's instead would print the game's name beside another page
    printing the wiki's.

    **`nameKey` is the title with apostrophes removed**, and it is what a query
    matches on. 24 item names carry one, and an apostrophe in a Cargo query is
    not a mismatch but a failure: Cargo strips backslashes before building SQL,
    so it cannot be escaped and it ends the string. Checked across all 2,461
    items, no two names share a key.

    **`picture` is the wiki file the picture index found for the item's sprite**,
    written only where it is not `<name>.png`: a page title that differs from
    its picture's name (`Halloween Pumpkin (Premium Helmet)`, the `(Dungeon)`
    copies) still draws its picture, and every other row leaves it out. A name
    held by several items (`Strung Jewels` on 23 ids, `Marvelous Obol Stack` on 6)
    or an item the game gives no name (its name is its id) is a placeholder: the
    sprite match for such a row belongs to no page, so it carries no picture.
    Only a `.png` is published: the item box draws pictures as `.png`, and the
    one item matched to a `.gif` (`Coins`) has no page.

    **Empty fields are left out of the row.** Every item carries the seven
    fields its kind shares with every other, and beyond that the blocks differ
    -- a helmet has fourteen more, a description item one. Writing all of them
    on every row costs about 290 KB of a 2 MB page limit for nothing, since a
    missing field and an empty one say the same thing to the module.
    """
    items = source.repo(ItemRepo)
    pictures = PictureIndex.for_version(source.version)
    names = {key: source.item_name(key) for key, _ in items.items()}
    uses = Counter(names.values())
    rows: list[dict[str, Any]] = []
    for key, one in items.items():
        name = names[key]
        row: dict[str, Any] = {
            "internalName": key,
            "name": name,
            "nameKey": name_key(name),
        }
        picture = pictures.of(SpecificItemRepo.__name__, key).file
        if picture.endswith(".png") and picture != f"{name}.png" and uses[name] == 1 and name != key:
            row["picture"] = picture
        if one.slab_order is not None:
            row["slabOrder"] = int(one.slab_order)
        held = one.specific.model_dump(by_alias=True) if one.specific else {}
        if "misc2" in held:
            held["misc2"] = misc_2_shown(held["misc2"], held.get("secondBonusRolled"))
        for field in ITEM_FIELDS:
            if field in FILLER_ROW_FIELDS and source.named_by_its_haul(key):
                continue
            row.update(item_field(field, held.get(field)))
        rows.append(row)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "items": len(rows),
        },
        "items": rows,
    }
    return DataPage(
        title="Module:Item/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Item-data.json",
    )
