"""``Module:StarSigns/data.json``: the star signs.

- **Signs** (`StarSignRepo`): each sign in the game's order, with its bonuses and
  its cost in star chart points. The game's placeholders (named ``Fillerz``)
  are left out.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.star_sign_repo import StarSignRepo

#: The name the game gives its placeholder signs, with a number after it.
PLACEHOLDER = "Fillerz"


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def star_signs_data(source: Source, version: str) -> DataPage:
    """The star signs."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "signs": [
            {
                "index": one.index,
                "name": said(one.name),
                "bonus": " ".join(said(line) for line in one.bonuses),
                "cost": one.cost,
            }
            for one in source.repo(StarSignRepo).as_list
            if not said(one.name).startswith(PLACEHOLDER)
        ],
    }
    return DataPage(
        title="Module:StarSigns/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="StarSigns-data.json",
    )
