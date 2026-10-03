"""``Module:EventShop/data.json``: every upgrade the event shop sells, and every edition that sold it.

`EventShopUpgradeRepo` holds this build's upgrades (name, description, price);
`EventShopHistoryRepo` every edition of the shop that sold each, from the
archived builds, **named as the wiki names it** (``Summer Break 2025``, from
`overrides/wiki/event_editions.toml`). Each upgrade lists its editions oldest
first, one per edition, with the price and the name it was sold at there; a
page draws the Source column and the earlier prices from them. The server key
and the build label are the game's internal names and are not published.

Refused: a sale whose edition the table names no edition for, which would
leave a Source cell short.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.misc.event_shop_history_repo import EventShopHistoryRepo
from idleonwikibot.repos.misc.event_shop_upgrade_repo import EventShopUpgradeRepo


class ShopRefused(ValueError):
    """A sale this cannot name without showing an internal name."""


def _editions(index: int, sold: Any) -> list[dict[str, Any]]:
    """Each edition that sold the upgrade, oldest first, once per price and name.

    The history holds one entry per archived build whose lineup changed, so an
    edition can appear more than once; it is listed again only where it sold
    the upgrade at another price or under another name.

    Raises:
        ShopRefused: A sale with no edition name.
    """
    out: list[dict[str, Any]] = []
    for one in sold.editions if sold else []:
        if not one.edition:
            raise ShopRefused(f"upgrade {index}: a sale in an edition the table does not name")
        event, _, year = str(one.edition).rpartition(" ")
        entry = {
            "edition": str(one.edition),
            "event": event,
            "year": int(year),
            "name": str(one.name) if one.name else None,
            "price": one.price,
        }
        if entry not in out:
            out.append(entry)
    return out


def _upgrades(source: Source) -> list[dict[str, Any]]:
    history = {one.index: one for one in source.repo(EventShopHistoryRepo).as_list}
    return [
        {
            "index": one.index,
            "name": str(one.name),
            "description": str(one.description),
            "price": one.price,
            "editions": _editions(one.index, history.get(one.index)),
        }
        for one in source.repo(EventShopUpgradeRepo).as_list
    ]


def event_shop_data(source: Source, version: str) -> DataPage:
    """Every event shop upgrade, in the game's order."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": _upgrades(source),
    }
    return DataPage(
        title="Module:EventShop/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="EventShop-data.json",
    )
