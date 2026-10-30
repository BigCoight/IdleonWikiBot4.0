"""``Module:ItemUses/data.json``: everything an item is spent on."""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cargo_fields import item_field
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.items.use_kind import UseKind
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_usage_repo import ItemUsageRepo

#: The place this page is filed under: ``places.toml``'s system.
PLACE = Place("Items")


def item_uses_data(source: Source, version: str) -> DataPage:
    """Everything an item is spent on, one row per use.

    1,813 rows over 613 items. The wiki answers this today with
    `{{Usedin}}`, **a live compound query run on 1,849 article pages** -- so
    every reader of every item page pays for it. A table is asked once.

    `repository` is provenance, as `origin` is on the sources: a row saying
    `AnvilRecipeRepo` is a row whose evidence can be found again.
    """
    rows: list[dict[str, Any]] = []
    for item, held in source.repo(ItemUsageRepo).items():
        for at, one in enumerate(held.uses, start=1):
            said = one.model_dump(by_alias=True)
            # A quest's key is `NPC: quest`, and the NPC is linked by its page's title.
            if one.kind == UseKind.Quest:
                npc, _, quest = str(one.key).partition(": ")
                said["key"] = f"{source.npc_name(npc)}: {quest}"
            row: dict[str, Any] = {"item": item, "ordering": at}
            for field in ("kind", "key", "repository", "quantity"):
                row.update(item_field(field, said.get(field)))
            rows.append(row)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "items": len(source.repo(ItemUsageRepo).items()),
            "uses": len(rows),
        },
        "uses": rows,
    }
    return DataPage(
        title="Module:ItemUses/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="ItemUses-data.json",
    )
