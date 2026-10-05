"""``Module:BirthdayCard/data.json``: what reading a Birthday Card drops.

`BirthdayCardRepo` holds each drop in the code's order with its chance: an item
and how many, or an anvil recipe, named by the item it crafts. The page names
each by the wiki's item name.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.item.birthday_card_repo import BirthdayCardRepo


def birthday_card_data(source: Source, version: str) -> DataPage:
    """The Birthday Card's drops."""
    drops = [
        {
            "item": source.item_name(one.recipe or one.item),
            "recipe": one.recipe is not None,
            "quantity": one.quantity,
            "chance": one.chance,
        }
        for one in source.repo(BirthdayCardRepo).as_list
    ]
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "drops": drops,
    }
    return DataPage(
        title="Module:BirthdayCard/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="BirthdayCard-data.json",
    )
