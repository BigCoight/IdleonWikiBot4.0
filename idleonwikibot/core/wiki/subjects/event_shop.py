"""``Module:EventShop/data.json``: every upgrade the event shop sells, with its history.

`EventShopUpgradeRepo` holds this build's upgrades (name, description, price);
`EventShopHistoryRepo` every edition of the shop that sold each, from the
archived builds. **The price is this build's; an edition that sold the upgrade
at another price, or under another name, is listed with it**, oldest first. An
edition that matches this build is left out.

Which events sold an upgrade is the wiki's: the repository's editions are one
per archived build whose lineup changed, not one per event, so the Source
column is carried on ``Data:Event Shop Notes``.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.misc.event_shop_history_repo import EventShopHistoryRepo
from idleonwikibot.repos.misc.event_shop_upgrade_repo import EventShopUpgradeRepo


def _upgrades(source: Source) -> list[dict[str, Any]]:
    history = {one.index: one for one in source.repo(EventShopHistoryRepo).as_list}
    out = []
    for one in source.repo(EventShopUpgradeRepo).as_list:
        sold = history.get(one.index)
        earlier = [
            {
                "build": edition.build,
                "event": edition.event_name or edition.event,
                "name": edition.name,
                "price": edition.price,
            }
            for edition in (sold.editions if sold else [])
            if edition.price != one.price or (edition.name and edition.name != one.name)
        ]
        out.append(
            {
                "index": one.index,
                "name": one.name,
                "description": one.description,
                "price": one.price,
                "earlier": earlier,
            }
        )
    return out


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
