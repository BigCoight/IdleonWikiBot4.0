"""``Module:NPCDialogue/data.json``: every line an NPC says, in order."""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki import npc as npc_module
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    name_key,
)
from idleonwikibot.repos.npc.npc_repo import NpcRepo


def dialogue_rows(source: Source) -> list[dict[str, Any]]:
    """Every line an NPC says, in the order it says them.

    1,550 lines across 121 NPCs, 348 of which carry a quest's title. **A title
    does not make a line a quest**: two lines carry one without being quests,
    which is why this table and the quest table are separate rather than joined.
    """
    rows: list[dict[str, Any]] = []
    for key, one in source.repo(NpcRepo).items():
        name = source.npc_name(str(key))
        for position, line in npc_module.spoken(one):
            rows.append(
                {
                    "npc": name,
                    "npcKey": name_key(name),
                    "position": position,
                    "text": npc_module._said(str(line.text)),
                    "quest": str(line.name),
                }
            )
    return rows


def dialogue_data(source: Source, version: str) -> DataPage:
    """What every NPC says, one row per line."""
    rows = dialogue_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "lines": len(rows),
            "npcs": len({one["npc"] for one in rows}),
        },
        "lines": rows,
    }
    return DataPage(
        title="Module:NPCDialogue/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="NPCDialogue-data.json",
    )
