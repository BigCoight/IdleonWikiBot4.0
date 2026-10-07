"""``Module:Gemshop/data.json``: what the gem shop sells, one row each.

A purchase whose price climbs carries ``costFormula``: the price of the next
purchase with ``L`` bought, in the calculator gadget's language.
"""

from __future__ import annotations

import functools
import string
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.subjects.card_pack import pack_summary
from idleonwikibot.subjects.shared import name_key, says

#: Item id prefixes the gem shop uses for its own services rather than for
#: things the game holds elsewhere. They resolve in the item data and the name
#: they resolve to is a placeholder shared across the block.
PLACEHOLDER_IDS = ("GemP", "GemQ", "Pdaily")


#: What the gem shop writes where a purchase has no limit. Not a count: the
#: 31 rows carrying it are the card packs, the arcade balls, the obol stacks
#: and Cosmic Candy, none of which stops after a hundred thousand.
UNLIMITED = 100000

#: What the shop's text field holds for a pack it gives no text: Eternal,
#: Galaxy, Smolderin and Spirit. Not a description.
NO_TEXT = "Blah"

#: The label on a description the bot computed rather than read.
FROM_CODE = "''From the pack's code:'' "


def gem_shop_rows(source: Source) -> list[dict[str, Any]]:
    """Everything the gem shop sells, in the order the shop draws it.

    **The slots the shop does not sell are dropped here**, and not by
    `GemShopItemRepo`, which keeps the grid whole for consumers that index it by
    position. 35 of the shop's 144 are not purchases: 33 shipped filled in with
    `NAME_OF_ITEM` and no price, which a page renders as rows reading "Name Of
    Item" against a cost of -1, and two more carrying a name and a price but no
    item at all.

    `slot` is kept even though the empties are not, so a slot the game fills in
    a later build is drawn where the game draws it. The shop's lists are eight
    long and mostly not full -- Time Candy sells four, then nothing until the
    eighth.

    **`itemDisplayName` is empty for 37 of the 111.** The shop sells services
    as well as items -- gem bundles, daily resets, chat rings -- and those rows
    name no item the game holds elsewhere. A page wanting a picture falls back
    to the purchase's own name.

    **A section is queried by `sectionKey`, not by its name.** `Dailies N'
    Resets` carries an apostrophe, and a section name reaching a Cargo query
    ends the SQL string early: `Section='Dailies N' Resets'`. The same reason
    `nameKey` exists, and the same fix.
    """
    # Asked of the renderer rather than read off the row: what the wiki calls a
    # thing is the renderer's answer, and a page taking the repository's instead
    # would print the game's name beside another page printing the wiki's.
    named = {key: source.item_name(key) for key, _ in source.repo(ItemRepo).items()}
    rows: list[dict[str, Any]] = []
    order = 0
    for _key, one in source.repo(GemShopItemRepo).items():
        if not one.sold:
            continue
        name = _shop_name(str(one.shop_name))
        order += 1
        rows.append(
            {
                "name": name,
                "nameKey": name_key(name),
                "internalName": str(one.item),
                "itemDisplayName": _item_named(named, str(one.item)),
                "tab": one.tab,
                "section": one.section,
                "sectionKey": name_key(one.section),
                "slot": one.slot,
                "order": order,
                "description": _described(source, str(one.item), says(str(one.description))[0]),
                "totalBonus": says(str(one.description))[1],
                "cost": whole(one.cost),
                "maxPurchases": _limit(one.max_purchases),
                "quantity": one.quantity,
                "costIncrement": whole(one.cost_increment),
                "no": whole(one.purchase_index),
            }
        )
        if one.cost is not None and one.cost_increment:
            rows[-1]["costFormula"] = cost_formula(float(one.cost), float(one.cost_increment))
    return rows


def cost_formula(cost: float, step: float) -> str:
    """The price of the next purchase with ``L`` bought: the game's ``GemCost``,
    ``round(L × step + cost)``, in the calculator gadget's language."""
    return check(f"jsround(L * {number(step)} + {number(cost)})")


def _described(source: Source, item: str, text: str) -> str:
    """The purchase's description; for a card pack, with its summary from code.

    **A pack's text is the game's where it has one, and the summary follows
    it, labelled.** The game's own is stale (Newbie's reads "Contains 3 cards
    from ." with the set left out; Ancient's says World 3 is not out yet), and
    ``Blah`` is no text at all, so there the summary stands alone.
    """
    summary = pack_summary(source, item) if item.startswith("CardPack") else None
    if summary is None:
        return text
    if text == NO_TEXT:
        return FROM_CODE + summary
    return f"{text}<br>{FROM_CODE}{summary}"


def _item_named(named: dict[str, str], item: str) -> str:
    """The item's own name, where the game actually holds one.

    **The shop's own ids carry a placeholder rather than a name.** Every
    ``GemP``/``GemQ`` id resolves in the item data, and the name it resolves to
    is shared: `Infinite Forge` sits on 23 of them and `Strung Jewels` on 23
    more, so Royal Egg Cap, Richelin Kitchen and Console Chip all read as
    `Infinite Forge`. `Pdaily` ids are the same. Those rows are the shop's own
    services rather than items it hands over, and their name is the purchase's.

    `DONTFILL` is the game's word for a row it has not written; 278 items carry
    it.

    Returns empty where there is no name, which is a page's cue to fall back to
    the purchase's own. The renderer hands back the id where nothing names a
    row, so that is what "no name" looks like here.
    """
    if item.startswith(PLACEHOLDER_IDS):
        return ""
    name = named.get(item, "")
    return "" if name in ("", item) else name


def _limit(most: int | None) -> int | None:
    """How many times a purchase can be made, or None where there is no limit.

    **A sentinel is not a count.** 31 rows carry 100000 -- the card packs, the
    arcade balls, the obol stacks, Cosmic Candy -- and none of them is a shop
    that stops after a hundred thousand. The wiki already draws these as an
    infinity, and a limit of None is what says so.
    """
    return None if most == UNLIMITED else most


def _shop_name(name: str) -> str:
    """A purchase named as a reader sees it rather than as the game shouts it.

    The shop writes `JUST_ONE,_PLEASE`; the underscores are already spaces by
    the time a `DisplayText` field holds it, and the capitals are the game's
    house style rather than the name. Lowercased before capitalising so the
    shouting does not survive.
    """
    return string.capwords(str(name).lower())


def _payload(source: Source, version: str) -> dict[str, Any]:
    """What the gem shop sells, one row each.

    Written to the title the wiki already uses for this data, so the module and
    the page reading it keep the names they have.
    """
    rows = gem_shop_rows(source)
    return {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "purchasables": len(rows),
            "sections": len({one["section"] for one in rows}),
        },
        "purchasables": rows,
    }


class Gemshop(Subject):
    """``Module:Gemshop/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Gemshop`` draws them itself."""

    purchasables = Table("_purchasables_rows", key="order", notes=False)

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _purchasables_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["purchasables"])

    def module_keys(self) -> dict[str, Any]:
        """The keys the module drew from before it read the tables, kept until
        the module reading the tables is live."""
        return dict(self._found())
