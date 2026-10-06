"""``Module:Dungeon/data.json``: the dungeons' monsters, the Crypt's rooms and the Basement's jobs.

`DungeonEnemyRepo` holds each monster's dungeon copy (``DungMobs``): health,
damage, the two credit chances, coins, the item and card chances.
`DungeonRoomRepo` holds the Crypt of Snakenhotep's rooms, `DungeonJobRepo` the
Glacial Basement's jobs. **Which dungeon a monster or a room belongs to is not
in these rows**: the pages name the ones they draw.

A room's or a job's text is published as the game writes it, its running
counter included (``{s left.``); the module leaves the counter out.

`FrogPartFacts` holds Grandfrog's Gazebo's frog parts: each part's item, the
monster that drops it and the chance, and the monster it summons;
`FrogCauldronStageFacts` each summoning stage's ingredients, from the first.
`DungeonKeychainBonusRepo` holds each keychain's tier and the bonus it rolls at
its three levels; a tier's second roll draws from its keychains' bonuses.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.dungeons.dungeon_enemy_repo import DungeonEnemyRepo
from idleonwikibot.repos.dungeons.dungeon_job_repo import DungeonJobRepo
from idleonwikibot.repos.dungeons.dungeon_keychain_bonus_repo import (
    DungeonKeychainBonusRepo,
)
from idleonwikibot.repos.dungeons.dungeon_room_repo import DungeonRoomRepo
from idleonwikibot.repos.dungeons.frog_cauldron_stage_facts import FrogCauldronStageFacts
from idleonwikibot.repos.dungeons.frog_part_facts import FrogPartFacts
from idleonwikibot.repos.item.specific_item_repo import SpecificItemRepo

#: ``card_value`` of a monster with no card.
NO_CARD = -1


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ").strip()


def _enemies(source: Source) -> list[dict[str, Any]]:
    return [
        {
            "internal": one.internal_name,
            "name": str(one.display_name) if one.display_name else source.enemy_name(one.internal_name),
            "health": one.health,
            "damage": one.damage,
            "credits": one.credit1_dr,
            "flurboCredits": one.credit2_dr,
            "coins": one.coins,
            "itemChance": one.item_drop_chance,
            "cardChance": None if one.card_value == NO_CARD else one.card_drop_chance,
        }
        for one in source.repo(DungeonEnemyRepo).as_list
        if one.display_name
    ]


def _frog_parts(source: Source) -> list[dict[str, Any]]:
    items = source.repo(SpecificItemRepo)
    out = []
    for one in source.repo(FrogPartFacts).as_list:
        item = items.get(str(one.item))
        out.append({
            "part": one.part, "item": source.item_name(str(one.item)),
            "description": said(getattr(item, "description", "") or ""),
            "source": source.enemy_name(str(one.source)),
            "summons": source.enemy_name(str(one.summons)) if one.summons else None,
            "chance": one.percent / 100 if one.percent is not None else None,
        })
    return out


def dungeon_data(source: Source, version: str) -> DataPage:
    """The dungeons' monsters, rooms and jobs."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "enemies": _enemies(source),
        "rooms": [
            {"room": one.index, "text": said(one.description),
             "pass": one.pass_score, "wazam": one.wazam_score}
            for one in source.repo(DungeonRoomRepo).as_list
        ],
        "jobs": [
            {"job": one.index, "text": said(one.description), "required": one.required_amount}
            for one in source.repo(DungeonJobRepo).as_list
        ],
        "frogParts": _frog_parts(source),
        "keychains": [
            {"tier": one.tier, "name": str(one.display_name),
             "bonuses": [{"bonus": str(b.bonus), "levels": [b.lvl1, b.lvl2, b.lvl3]} for b in one.bonuses]}
            for one in source.repo(DungeonKeychainBonusRepo).as_list
        ],
        "grandfroggers": [
            {"stage": one.stage,
             "ingredients": [{"item": source.item_name(str(part.item)), "count": part.count} for part in one.ingredients]}
            for one in source.repo(FrogCauldronStageFacts).as_list
        ],
    }
    return DataPage(
        title="Module:Dungeon/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Dungeon-data.json",
    )
