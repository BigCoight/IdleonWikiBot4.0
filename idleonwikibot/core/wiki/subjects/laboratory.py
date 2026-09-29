"""``Module:Laboratory/data.json``: the Laboratory's mainframe nodes.

- **Nodes** (`LabBonusRepo`): each node on the mainframe from the start, in the
  game's order, with its text.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world4.lab_bonus_repo import LabBonusRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def laboratory_data(source: Source, version: str) -> DataPage:
    """The Laboratory's mainframe nodes."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "nodes": [
            {"name": said(one.name), "text": said(one.description)}
            for one in source.repo(LabBonusRepo).as_list
        ],
    }
    return DataPage(
        title="Module:Laboratory/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Laboratory-data.json",
    )
