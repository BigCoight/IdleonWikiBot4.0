"""``Module:SetBonuses/data.json``: every equipment set and the bonus it gives.

`EquipmentSetRepo` holds each set in the game's display order: its armour (all
worn), its tools and weapons with how many of each the set needs, and its
bonus text with the value its mark stands for.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.misc.equipment_set_repo import EquipmentSetRepo


def set_bonuses_data(source: Source, version: str) -> DataPage:
    """Each set's pieces, the tools and weapons it needs, and its bonus."""
    sets = sorted(source.repo(EquipmentSetRepo).as_list, key=lambda one: one.display_order)
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "sets": [
            {
                "name": " ".join(word.capitalize() for word in str(one.name).split("_")),
                "armour": [source.item_name(item) for item in one.armour],
                "tools": [source.item_name(item) for item in one.tools],
                "toolsRequired": one.tools_required,
                "weapons": [source.item_name(item) for item in one.weapons],
                "weaponsRequired": one.weapons_required,
                "bonus": one.bonus_value,
                "text": str(one.description).replace("_", " "),
            }
            for one in sets
        ],
    }
    return DataPage(
        title="Module:SetBonuses/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="SetBonuses-data.json",
    )
