"""Where each anvil recipe is unlocked: drops, task unlocks, Merit Shops, quests and items."""

from __future__ import annotations

from collections import defaultdict
from typing import Any

from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.models.enums.drop_kind import DropKind
from idleonwikibot.models.item.anvil_recipe_source import (
    AnvilRecipeSources,
    RecipeSource,
    RecipeSourceKind,
)
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.enemy.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemy.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.item.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.misc.task_unlock_repo import TaskUnlockRepo
from idleonwikibot.repos.npc.npc_repo import NpcRepo

FACT = "anvil_recipe_unlocks"
#: Stencyl's scene table (id to the scene's name, which is the map's internal name). Absent
#: where the capture had no packed asset blob; a map unlock is then left out.
SCENES = "_scenes"
ACHIEVEMENTS = "RegAchieves"
#: A dropped recipe's item: ``SmithingRecipes<tab from 1>``, its quantity the recipe.
RECIPE_ITEM = "SmithingRecipes"


def _tab(item: str) -> int:
    return int(item.removeprefix(RECIPE_ITEM) or 1) - 1


class AnvilRecipeSourceRepo(Repository[AnvilRecipeSources]):
    """One row per anvil recipe, keyed ``tab:recipe`` (both from 0), with every source found.

    Beyond drops and shops, the code's own unlocks: a tab's first recipes, a
    recipe opened by crafting the one before it, an achievement's reward, and a
    map entered. Crafting is left off a recipe the tab starts with: the loader
    unlocks those at every load, so the craft never is what opens it. A recipe
    nothing unlocks keeps its row, with no source.
    """

    sections = (FACTS, ACHIEVEMENTS)
    category = "Items"

    recipes: AnvilRecipeRepo
    monsters: MonsterDropRepo
    tables: DropTableRepo
    task_unlocks: TaskUnlockRepo
    npcs: NpcRepo

    def build(self) -> None:
        found: dict[tuple[int, int], list[RecipeSource]] = defaultdict(list)
        for monster in self.monsters.as_list:
            for drop in monster.drops:
                if drop.kind is DropKind.Recipe:
                    found[(_tab(drop.item), int(drop.quantity))].append(
                        RecipeSource(kind=RecipeSourceKind.Monster, reference=monster.monster, chance=drop.chance))
        for table in self.tables.as_list:
            for drop in table.drops:
                if drop.kind is DropKind.Recipe:
                    found[(_tab(drop.item), int(drop.quantity))].append(
                        RecipeSource(kind=RecipeSourceKind.Table, reference=table.name, chance=drop.chance))
        for world in self.task_unlocks.as_list:
            for tier, unlocks in enumerate(world.tiers):
                for unlock in unlocks:
                    found[(int(unlock.tab), int(unlock.recipe))].append(
                        RecipeSource(kind=RecipeSourceKind.TaskUnlock, world=world.world, order=tier))
        for npc in self.npcs.as_list:
            for quest in npc.quests:
                for reward in quest.rewards:
                    if reward.kind is ComponentKind.Recipe:
                        found[(_tab(str(reward.item)), int(reward.quantity))].append(
                            RecipeSource(kind=RecipeSourceKind.Quest, reference=npc.internal_name, quest=quest.internal_name))
        fact = code_fact(self, FACT)
        if fact is not None:
            quests = {(npc.internal_name, quest.index): quest.internal_name for npc in self.npcs.as_list for quest in npc.quests}
            for drop in fact["drops"]:
                by = drop["by"]
                for recipe in drop["recipes"]:
                    if by == "quest":
                        source = RecipeSource(kind=RecipeSourceKind.Quest, reference=drop["name"],
                                              quest=quests.get((drop["name"], int(drop["quest"])), str(drop["quest"])))
                    elif by == "monster":
                        source = RecipeSource(kind=RecipeSourceKind.Monster, reference=drop["name"])
                    else:
                        source = RecipeSource(kind=RecipeSourceKind.Item, reference=drop["name"], chance=drop.get("chance"))
                    found[(int(drop["tab"]), int(recipe))].append(source)
            for shop in fact["merit"]:
                for purchase, recipe in enumerate(shop["recipes"], start=1):
                    found[(int(shop["tab"]), int(recipe))].append(
                        RecipeSource(kind=RecipeSourceKind.MeritShop, world=int(shop["world"]), order=purchase))
            for dream in fact.get("dreams", []):
                found[(int(dream["tab"]), int(dream["recipe"]))].append(
                    RecipeSource(kind=RecipeSourceKind.Equinox, order=int(dream["dream"])))
            self._code_unlocks(fact, found)
        for one in self.recipes.as_list:
            key = (int(one.tab) - 1, int(one.craft_number) - 1)
            row = AnvilRecipeSources(tab=key[0], recipe=key[1], sources=found.get(key, []))
            self.add(row.key, row)

    def _code_unlocks(self, fact: dict[str, Any], found: dict[tuple[int, int], list[RecipeSource]]) -> None:
        """The starts, crafting chain, achievements and maps the code fact records."""
        starts = {(int(one["tab"]), int(recipe)) for one in fact.get("starts", []) for recipe in one["recipes"]}
        for key in sorted(starts):
            found[key].append(RecipeSource(kind=RecipeSourceKind.Start))
        items = {(int(one.tab) - 1, int(one.craft_number) - 1): str(one.internal_name) for one in self.recipes.as_list}
        for one in fact.get("crafted", []):
            key = (int(one["tab"]), int(one["recipe"]))
            crafted = items.get((int(one["after_tab"]), int(one["after"])))
            if key in starts:
                continue
            if crafted is None:
                self.version.problem(f"anvil recipe {key} unlocks by crafting {one['after_tab']}:{one['after']}, which no recipe is")
                continue
            found[key].append(RecipeSource(kind=RecipeSourceKind.Crafting, reference=crafted))
        achievements = self.section(ACHIEVEMENTS)
        for one in fact.get("achievements", []):
            at = int(one["achievement"])
            if at >= len(achievements):
                self.version.problem(f"anvil recipe unlock names achievement {at}, past RegAchieves")
                continue
            found[(int(one["tab"]), int(one["recipe"]))].append(
                RecipeSource(kind=RecipeSourceKind.Achievement, reference=str(achievements[at][0])))
        rows = self.version.section(SCENES) if self.version.has_section(SCENES) else []
        scenes = {int(row["id"]): str(row.get("name") or "") for row in rows if row.get("id") is not None}
        for one in fact.get("scenes", []):
            scene = scenes.get(int(one["scene"]), "")
            if not scene:
                self.version.problem(f"anvil recipe unlock in scene {one['scene']}, which the scene table does not name")
                continue
            found[(int(one["tab"]), int(one["recipe"]))].append(RecipeSource(kind=RecipeSourceKind.Map, reference=scene))
