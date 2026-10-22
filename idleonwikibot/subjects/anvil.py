"""``Module:Anvil/data.json``: every anvil recipe, tab by tab, and where it is unlocked.

- **Recipes** (`AnvilRecipeRepo`): per tab, in the game's order, each recipe's
  item, EXP, Smithing level and the items it costs.
- **Tiers**: each tab's recipe item without its ``Recipe`` (``Beginner``).
- **Recipe From** (`AnvilRecipeSourceRepo`): each way the game unlocks it -- a
  monster's drop, a shared drop table (with the monsters that roll it), a
  world's task unlocks or Merit Shop purchase, a quest, an item used, an
  Equinox dream, the start of the tab, crafting another recipe, an achievement,
  or a map entered. A recipe nothing in the code unlocks has none.
- **Production** (`AnvilProductionRepo`): what the anvil can be set to produce, in
  the game's order: the Smithing level each needs, its EXP and time per item, and
  the time per EXP. Smithing's Production Items table, and the box on each
  produced item's page (``{{ProductionSlot}}``, its row by ``item_name``).

A tab's recipes are a declared table. ``Module:Anvil`` keeps the tab picker,
the recipe templates (``ForgeSlot``) and the recipe lookups other modules read,
from the published ``tabs``.
"""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.item.anvil_produce import AnvilProduce
from idleonwikibot.models.item.anvil_recipe_source import RecipeSource, RecipeSourceKind
from idleonwikibot.repos.enemy.drop_table_source_repo import DropTableSourceRepo
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.item.anvil_production_repo import AnvilProductionRepo
from idleonwikibot.repos.item.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.item.anvil_recipe_source_repo import (
    RECIPE_ITEM,
    AnvilRecipeSourceRepo,
)
from idleonwikibot.repos.misc.achievement_repo import AchievementRepo
from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.subjects.shared import chance_text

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


def _tabs(source: Source) -> list[dict[str, Any]]:
    """Every anvil recipe and where it is unlocked, tab by tab."""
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
    return [
        {"tab": tab, "tier": source.item_name(f"{RECIPE_ITEM}{tab}").removesuffix(RECIPE), "recipes": recipes}
        for tab, recipes in sorted(tabs.items())
    ]


#: The Tasks page of each world, by the game's world number from 0.
WORLDS = ("Blunder Hills", "Yum Yum Desert", "Frostbite Tundra", "Hyperion Nebula", "Smolderin' Plateau",
          "Spirited Valley", "Shimmerfin Deep")


def _world(number: int) -> str:
    return WORLDS[number] if 0 <= number < len(WORLDS) else f"World {number + 1}"


def unlocked_by(one: dict[str, Any]) -> str:
    """One way a recipe is unlocked, as wikitext that says what it is (a monster's
    drop is listed apart, linked only where its page exists)."""
    kind = one["kind"]
    if kind == "Table":
        return (f"Drop table: {{{{Tooltip|{', '.join(one['monsters'])}|[[{one['name']}]]|nocolor=true|"
                "nospace=1}}")
    if kind == "TaskUnlock":
        return f"[[Tasks/Unlocks|{_world(one['world'])} Task Unlocks]]"
    if kind == "MeritShop":
        world = _world(one["world"])
        return f"[[Tasks/{world}#Merit_Shop|{world} Merit Shop]] (purchase {int(one['order'])})"
    if kind == "Quest":
        return f"Quest: [[{one['npc']}#{one['quest']}|{one['quest']}]]"
    if kind == "Item":
        return f"Using {{{{ItemDisplay|{one['name']}}}}} {chance_text(one['chance'])}"
    if kind == "Equinox":
        return f"[[Equinox|Equinox Dream {int(one['order'])}]]"
    if kind == "Start":
        return "Start of the tab"
    if kind == "Crafting":
        return f"Crafting {{{{ItemDisplay|{one['name']}}}}}"
    if kind == "Achievement":
        # The Achievements page is a tab per world.
        tab = f"#tabber-{one['world'].replace(' ', '_')}" if one.get("world") else ""
        return f"Achievement: [[Achievements{tab}|{one['name']}]]"
    if kind == "Map":
        return f"Entering [[{one['name']}]]"
    return ""


class Anvil(Subject):
    """One anvil tab's recipes; the tab picker, the recipe templates and the recipe
    lookups other modules read stay in ``Module:Anvil``."""

    # One tab's recipes (tab=; an article's tab page names its number in its
    # title). Where a recipe is unlocked: the monsters that drop it as one
    # "Dropped by" entry, then the rest.
    tab = Table("recipe_rows", key="item", filters=("tab",), notes=False)
    tabs = Table("tab_list", key="tab", notes=False)
    # What the anvil produces. An item page's box draws its own row (item_name=)
    # with the slot number in place of the item.
    production = Table(
        AnvilProductionRepo, key="item", caption="Production Items", form="table",
        filters=("item_name",),
        columns=[
            col.amount("[[File:Smithing.png|25px|link=Smithing]]", "level_requirement", id="level"),
            col.amount("No", "slot"),
            col.item("Item", "item_name"),
            col.amount("Exp Per Craft", "exp"),
            col.amount("Production Per Craft", "time"),
            col.number("Production Per Exp", "time_per_exp", format="%.2f"),
        ],
    )

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """A tab page's call names its tab, as its title's number did."""
        found = re.search(r"(\d+)$", page or "")
        if function == "tab" and "|tab=" not in args and found:
            return function, f"|tab={found.group(1)}{args}"
        return function, args

    def recipe_rows(self) -> list[dict[str, Any]]:
        out = []
        for tab in _tabs(self.source):
            for recipe in tab["recipes"]:
                monsters = [{"name": one["name"]} for one in recipe["from"] if one["kind"] == "Monster"]
                others = [unlocked_by(one) for one in recipe["from"] if one["kind"] != "Monster"]
                out.append({
                    "tab": tab["tab"], "tier": tab["tier"], "item": recipe["item"], "craft": recipe["craft"],
                    "exp": recipe["exp"], "level": recipe["level"], "costs": recipe["costs"],
                    "monsters": monsters, "others": others, "others_before": "; " if monsters else "",
                })
        return out

    def item_name(self, one: AnvilProduce) -> str:
        """The produced item's name, as its page is titled."""
        return self.source.item_name(str(one.item))

    def time_per_exp(self, one: AnvilProduce) -> float | None:
        """The production time one EXP takes; none where an item pays no EXP."""
        return int(one.time) / int(one.exp) if int(one.exp) else None

    def tab_list(self) -> list[dict[str, Any]]:
        """The tabs, each with its tier and recipes: `Module:Anvil`'s picker reads them."""
        return _tabs(self.source)
