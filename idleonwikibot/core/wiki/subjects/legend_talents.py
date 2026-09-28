"""``Module:LegendTalents/data.json``: the Legend Talents.

`LegendTalentRepo` holds the forty talents in the game's order: name, the most
levels, the bonus per level its text's `{` stands for, and the game's text,
marks and all.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.legend_talent_repo import LegendTalentRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def legend_talents_data(source: Source, version: str) -> DataPage:
    """The Legend Talents."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "talents": [
            {"name": said(one.name), "maxLevel": one.max_level, "perLevel": one.bonus_value,
             "text": said(one.description)}
            for _key, one in source.repo(LegendTalentRepo).items()
        ],
    }
    return DataPage(
        title="Module:LegendTalents/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="LegendTalents-data.json",
    )
