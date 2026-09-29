"""``Module:MultiMeritocracy/data.json``: Multi Meritocracy's bonuses.

- **Bonuses** (`MeritocracyBonusRepo`): each bonus with its text and value.
  Entry 0 ("Multiplies everything in the game by 1.00x", value 0) is the list's
  placeholder and is left out.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.meritocracy_bonus_repo import MeritocracyBonusRepo

#: The first entry that is a bonus.
FIRST_BONUS = 1


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def multi_meritocracy_data(source: Source, version: str) -> DataPage:
    """Multi Meritocracy's bonuses."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "bonuses": [
            {"index": one.index, "text": said(one.description), "value": one.bonus}
            for one in source.repo(MeritocracyBonusRepo).as_list
            if one.index >= FIRST_BONUS
        ],
    }
    return DataPage(
        title="Module:MultiMeritocracy/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="MultiMeritocracy-data.json",
    )
