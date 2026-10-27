"""``Module:NPCDialogue/data.json``: every line an NPC says, in order.

Two sources: the NPC list (`NpcRepo`), and the lines the game's code hands its
dialogue box (`DialogueLineRepo`) for every speaker the NPC list does not hold
-- a boss, a sign, a scene. **A speaker is named as the game passes it to the
dialogue box**, underscores made spaces (`King_Doot` is `King Doot`); a code
line whose speaker shares a name with an NPC is that NPC's, after its own.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki import npc as npc_module
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.npcs.dialogue_line_repo import DialogueLineRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.subjects._core.shared import name_key

#: The place this page is filed under: ``places.toml``'s system.
PLACE = Place("NPCs")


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
    rows += _code_lines(source, rows)
    return rows


def _code_lines(source: Source, rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The code's lines for every speaker the NPC list does not hold, in its order."""
    held = set(source.repo(NpcRepo).by_key)
    after: dict[str, int] = {}
    for one in rows:
        after[one["npc"]] = max(after.get(one["npc"], 0), one["position"] + 1)
    found: list[dict[str, Any]] = []
    for line in source.repo(DialogueLineRepo).as_list:
        if line.speaker in held:
            continue
        name = " ".join(line.speaker.replace("_", " ").split())
        position = after.get(name, 0)
        after[name] = position + 1
        found.append({
            "npc": name,
            "npcKey": name_key(name),
            "position": position,
            "text": npc_module._said(str(line.text)),
            "quest": "",
        })
    return found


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
