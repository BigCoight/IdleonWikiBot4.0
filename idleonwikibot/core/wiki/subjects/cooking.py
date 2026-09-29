"""``Module:Cooking/data.json``: Cooking's meals.

- **Meals** (`CookingMealRepo`): each meal in the game's order, with its bonus text,
  amount per level and flavour text.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world4.cooking_meal_repo import CookingMealRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def cooking_data(source: Source, version: str) -> DataPage:
    """Cooking's meals."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "meals": [
            {
                "name": said(one.name),
                "text": said(one.bonus_text),
                "perLevel": one.bonus_qty,
                "flavour": said(one.description),
            }
            for one in source.repo(CookingMealRepo).as_list
        ],
    }
    return DataPage(
        title="Module:Cooking/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Cooking-data.json",
    )
