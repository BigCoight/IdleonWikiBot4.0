"""``Module:NPC/data.json``: each NPC's infobox facts."""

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
from idleonwikibot.repos.enemy.enemy_rules_repo import EnemyRulesRepo
from idleonwikibot.repos.npc.npc_repo import NpcRepo


def card_grants(source: Source) -> dict[str, dict[str, Any]]:
    """Cards the game hands over when a player first meets an NPC, by NPC.

    Bandit Bob's: ten of his card at the first meeting, if the player stands on
    the map's first platform (`EnemyRulesRepo`'s code drops). Elsewhere he hits
    for 999,999 instead.
    """
    rules = source.repo(EnemyRulesRepo).rules()
    return {
        one.monster: {
            "card": source.card_name(one.item),
            "quantity": float(one.quantity),
            "condition": one.condition,
            "platform": one.node,
        }
        for one in (rules.code_drops if rules else [])
        if one.condition == "first_meeting"
    }


def npc_rows(source: Source) -> list[dict[str, Any]]:
    """Each NPC's infobox facts.

    **Only the world is the game's.** It comes from the seven `RANDOlist`
    entries grouping NPCs by world. Location and type are the wiki's, written
    down in `overrides/tables/npc_heads.toml` because the game says neither.

    The three joke fields are the wiki's: no section holds a star sign, a
    maiden name or a birth weight. `NpcHeadRepo` takes the values recorded in
    `npc_heads.toml` and rolls the rest from the NPC's name.

    **The note is not here.** It is written on the NPC's own article, which is
    where somebody adding one looks.

    ``cardGrant`` is set on an NPC whose first meeting hands over cards; the
    infobox reads it straight from this page.
    """
    rows: list[dict[str, Any]] = []
    grants = card_grants(source)
    for key, one in source.repo(NpcRepo).items():
        head = one.head
        name = source.npc_name(str(key))
        rows.append(
            {
                "name": name,
                "nameKey": name_key(name),
                "internalName": str(one.internal_name),
                "world": str(getattr(head, "world", "") or ""),
                "location": str(getattr(head, "location", "") or ""),
                "kind": str(getattr(head, "kind", "") or ""),
                "questCount": len(one.quests),
                "dialogueLines": len(npc_module.spoken(one)),
                "birthWeight": getattr(head, "birth_weight", None) if head else None,
                "starSign": str(getattr(head, "star_sign", "") or ""),
                "mothersMaidenName": str(getattr(head, "mothers_maiden_name", "") or ""),
            }
        )
        grant = grants.get(str(one.internal_name))
        if grant is not None:
            # Read from the JSON by Module:NPC's p.card, not stored in Cargo.
            rows[-1]["cardGrant"] = grant
    rows.sort(key=lambda row: row["name"])
    return rows


def npc_data(source: Source, version: str) -> DataPage:
    """The NPCs themselves, one row each."""
    rows = npc_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "npcs": len(rows),
        },
        "npcs": rows,
    }
    return DataPage(
        title="Module:NPC/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="NPC-data.json",
    )
