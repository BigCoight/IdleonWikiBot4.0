"""``Module:Anvil/data.json``: every anvil recipe, tab by tab, and where it is unlocked.

- **Recipes** (`AnvilRecipeRepo`): per tab, in the game's order, each recipe's
  item, EXP, Smithing level and the items it costs.
- **Tiers**: each tab's recipe item without its ``Recipe`` (``Beginner``).
- **Recipe From** (`AnvilRecipeSourceRepo`): each way the game unlocks it -- a
  monster's drop, a shared drop table (with the monsters that roll it), a
  world's task unlocks or Merit Shop purchase, a quest, an item used, an
  Equinox dream, the start of the tab, crafting another recipe, an achievement,
  or a map entered. A recipe nothing in the code unlocks has none.
"""

from __future__ import annotations

import json
from collections import defaultdict
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.item.anvil_recipe_source import RecipeSource, RecipeSourceKind
from idleonwikibot.repos.enemy.drop_table_source_repo import DropTableSourceRepo
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.item.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.item.anvil_recipe_source_repo import (
    RECIPE_ITEM,
    AnvilRecipeSourceRepo,
)
from idleonwikibot.repos.misc.achievement_repo import AchievementRepo
from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.npc.npc_repo import NpcRepo

#: The suffix the recipe items' names carry: ``Beginner Recipe``.
RECIPE = " Recipe"


def _said(text: object) -> str:
    return str(text).replace("_", " ")


def _source(one: RecipeSource, source: Source, names: dict[str, str], tables: dict[str, list[str]],
            quests: dict[tuple[str, str], tuple[str, str]], maps: dict[str, str],
            worlds: dict[str, str]) -> dict[str, Any]:
    kind = one.kind
    if kind is RecipeSourceKind.Start:
        return {"kind": kind.value}
    if kind is RecipeSourceKind.Crafting:
        return {"kind": kind.value, "name": source.item_name(one.reference)}
    if kind is RecipeSourceKind.Achievement:
        name = _said(one.reference)
        return {"kind": kind.value, "name": name, "world": worlds.get(name, "")}
    if kind is RecipeSourceKind.Map:
        return {"kind": kind.value, "name": maps.get(one.reference) or _said(one.reference)}
    if kind is RecipeSourceKind.Monster:
        return {"kind": kind.value, "name": names.get(one.reference, _said(one.reference))}
    if kind is RecipeSourceKind.Table:
        return {"kind": kind.value, "name": one.reference, "monsters": tables.get(one.reference, [])}
    if kind in (RecipeSourceKind.TaskUnlock, RecipeSourceKind.MeritShop):
        return {"kind": kind.value, "world": one.world, "order": one.order}
    if kind is RecipeSourceKind.Quest:
        npc, quest = quests.get((one.reference, one.quest), (_said(one.reference), _said(one.quest)))
        return {"kind": kind.value, "npc": npc, "quest": quest}
    if kind is RecipeSourceKind.Item:
        return {"kind": kind.value, "name": source.item_name(one.reference), "chance": one.chance}
    return {"kind": kind.value, "order": one.order}


def anvil_data(source: Source, version: str) -> DataPage:
    """Every anvil recipe and where it is unlocked."""
    names = {str(one.internal_name): _said(one.name) for one in source.repo(MonsterRepo).as_list}
    tables = {one.name: sorted({names.get(entry.name, _said(entry.name)) for entry in one.sources})
              for one in source.repo(DropTableSourceRepo).as_list}
    quests = {(npc.internal_name, quest.internal_name): (_said(npc.name), _said(quest.name))
              for npc in source.repo(NpcRepo).as_list for quest in npc.quests}
    maps = {str(one.internal_name): _said(one.name) for one in source.repo(MapRepo).as_list if one.name}
    worlds = {_said(one.name): str(one.world) for one in source.repo(AchievementRepo).as_list}
    sources = source.repo(AnvilRecipeSourceRepo)
    tabs: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for one in sorted(source.repo(AnvilRecipeRepo).as_list, key=lambda r: (r.tab, r.craft_number)):
        found = sources.get(f"{one.tab - 1}:{one.craft_number - 1}")
        tabs[one.tab].append({
            "craft": one.craft_number, "item": source.item_name(one.internal_name),
            "exp": one.exp_given, "level": one.level_req_to_craft,
            "costs": [{"item": source.item_name(str(part.item)), "quantity": part.quantity} for part in one.components],
            "from": [_source(s, source, names, tables, quests, maps, worlds) for s in (found.sources if found else [])],
        })
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "tabs": [
            {"tab": tab, "tier": source.item_name(f"{RECIPE_ITEM}{tab}").removesuffix(RECIPE), "recipes": recipes}
            for tab, recipes in sorted(tabs.items())
        ],
    }
    return DataPage(
        title="Module:Anvil/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Anvil-data.json",
    )
