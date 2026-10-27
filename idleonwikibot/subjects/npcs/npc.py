"""``Module:NPC/data.json``: each NPC's infobox facts."""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki import npc as npc_module
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.enemy.enemy_rules import ENEMY_RULES
from idleonwikibot.models.npcs.npc import Npc
from idleonwikibot.models.npcs.npc_appearance import NpcAppearance
from idleonwikibot.models.npcs.npc_place import PlacementEvidence
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import published
from idleonwikibot.repos.enemies.enemy_rules import EnemyRules
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.npcs.npc_appearance_facts import NpcAppearanceFacts
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.subjects._core.shared import name_key

#: The place this page is filed under: ``places.toml``'s system.
PLACE = Place("NPCs")


def card_grants(source: Source) -> dict[str, dict[str, Any]]:
    """Cards the game hands over when a player first meets an NPC, by NPC.

    Bandit Bob's: ten of his card at the first meeting, if the player stands on
    the map's first platform (`EnemyRulesFacts`'s code drops). Elsewhere he hits
    for 999,999 instead.
    """
    rules = source.repo(EnemyRules).only(published(ENEMY_RULES))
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


def placed(one: Npc, worlds: dict[str, str]) -> tuple[str, str]:
    """An NPC's location and world, the game's where the game says.

    **The location is the maps the game stands the NPC on**: those whose map
    file holds its actor (`PlacementEvidence.Actor` or `Both`), else the maps
    whose main-NPC row names it (`Main`), as Jelly's Jellofish Fields is. A
    main-NPC row alone does not stand an NPC on a boss or colosseum map it is
    only about. Maps are given by the name the game shows, joined with ", ";
    a map whose shown name is its internal name (`TutorialA`) counts as
    unnamed. Where the game places the NPC nowhere, the wiki's location in
    `overrides/tables/npc_heads.toml` stands.

    **The world** is the game's `RANDOlist` grouping, and where that leaves the
    NPC out, the world of the first map it stands on (`MapRepo`).
    """
    head = one.head
    named = [place for place in one.derived_maps
             if place.name and place.name != place.internal_name]
    standing = [place for place in named if place.evidence is not PlacementEvidence.Main]
    shown = [place.name for place in (standing or named)]
    location = ", ".join(dict.fromkeys(shown)) or str(getattr(head, "location", "") or "")
    world = str(getattr(head, "world", "") or "")
    if not world:
        world = next((worlds[place.internal_name] for place in one.derived_maps
                      if worlds.get(place.internal_name)), "")
    return location, world


def _appears(shown: NpcAppearance) -> dict[str, Any]:
    """When the game shows an NPC, as the data page writes it."""
    said = shown.model_dump(exclude_none=True)
    names = {"first_level": "firstCharacterLevel", "highest_level": "highestLevel", "talk_level": "talkLevel"}
    return {names.get(key, key): value for key, value in said.items() if key != "npc" and value != []}


def npc_rows(source: Source) -> list[dict[str, Any]]:
    """Each NPC's infobox facts.

    **World and location are the game's** where the game says (`placed`).
    Type is the wiki's, written down in `overrides/tables/npc_heads.toml`
    because the game does not say it.

    The three joke fields are the wiki's: no section holds a star sign, a
    maiden name or a birth weight. `NpcHeadRepo` takes the values recorded in
    `npc_heads.toml` and rolls the rest from the NPC's name.

    **The note is not here.** It is written on the NPC's own article, which is
    where somebody adding one looks.

    ``cardGrant`` is set on an NPC whose first meeting hands over cards; the
    infobox reads it straight from this page. ``appears`` is set on an NPC the
    game shows only from a level or to some classes (`NpcAppearanceFacts`).
    """
    rows: list[dict[str, Any]] = []
    grants = card_grants(source)
    appearance = source.repo(NpcAppearanceFacts)
    worlds = {key: one.world for key, one in source.repo(MapRepo).items()}
    for key, one in source.repo(NpcRepo).items():
        head = one.head
        name = source.npc_name(str(key))
        location, world = placed(one, worlds)
        rows.append(
            {
                "name": name,
                "nameKey": name_key(name),
                "internalName": str(one.internal_name),
                "world": world,
                "location": location,
                "kind": str(getattr(head, "kind", "") or ""),
                "questCount": len(one.quests),
                "dialogueLines": len(npc_module.spoken(one)),
                "birthWeight": getattr(head, "birth_weight", None) if head else None,
                "starSign": str(getattr(head, "star_sign", "") or ""),
                "mothersMaidenName": str(getattr(head, "mothers_maiden_name", "") or ""),
            }
        )
        shown = appearance.get(str(one.internal_name))
        if shown is not None:
            # Read from the JSON by the infobox, like ``cardGrant``, not stored in Cargo.
            rows[-1]["appears"] = _appears(shown)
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
