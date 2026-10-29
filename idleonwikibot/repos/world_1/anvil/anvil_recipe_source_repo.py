"""Where each anvil recipe is unlocked: drops, task unlocks, Merit Shops, quests and items."""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.core.extract.game_values import whole
from idleonwikibot.facts.world_1.anvil.anvil_recipe_unlocks import (
    ANVIL_RECIPE_UNLOCKS,
    AnvilRecipeUnlocksRecord,
)
from idleonwikibot.models._core.component_kind import ComponentKind
from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models.world_1.anvil.anvil_recipe_source import (
    AnvilRecipeSources,
    RecipeSource,
    RecipeSourceKind,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.tasks.task_unlock_repo import TaskUnlockRepo
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo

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

    sections = (ACHIEVEMENTS,)
    place = Place("Anvil")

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
        fact = self.fact(ANVIL_RECIPE_UNLOCKS)
        if fact is not None:
            quests = {(npc.internal_name, quest.index): quest.internal_name for npc in self.npcs.as_list for quest in npc.quests}
            for dropped in fact.drops:
                by = dropped.by
                for recipe in dropped.recipes:
                    if by == "quest":
                        if dropped.quest is None:
                            self.version.problem(f"anvil recipe {dropped.tab}:{recipe} unlocks by a quest it does not number")
                            continue
                        source = RecipeSource(kind=RecipeSourceKind.Quest, reference=dropped.name,
                                              quest=quests.get((dropped.name, int(dropped.quest)), str(dropped.quest)))
                    elif by == "monster":
                        source = RecipeSource(kind=RecipeSourceKind.Monster, reference=dropped.name)
                    else:
                        source = RecipeSource(kind=RecipeSourceKind.Item, reference=dropped.name, chance=dropped.chance)
                    found[(int(dropped.tab), int(recipe))].append(source)
            for shop in fact.merit:
                for purchase, recipe in enumerate(shop.recipes, start=1):
                    found[(int(shop.tab), int(recipe))].append(
                        RecipeSource(kind=RecipeSourceKind.MeritShop, world=int(shop.world), order=purchase))
            for dream in fact.dreams:
                found[(int(dream.tab), int(dream.recipe))].append(
                    RecipeSource(kind=RecipeSourceKind.Equinox, order=int(dream.dream)))
            self._code_unlocks(fact, found)
        for one in self.recipes.as_list:
            key = (int(one.tab) - 1, int(one.craft_number) - 1)
            row = AnvilRecipeSources(tab=key[0], recipe=key[1], sources=found.get(key, []))
            self.add(row.key, row)

    def _code_unlocks(self, fact: AnvilRecipeUnlocksRecord, found: dict[tuple[int, int], list[RecipeSource]]) -> None:
        """The starts, crafting chain, achievements and maps the code fact records."""
        starts = {(int(one.tab), int(recipe)) for one in fact.starts for recipe in one.recipes}
        for key in sorted(starts):
            found[key].append(RecipeSource(kind=RecipeSourceKind.Start))
        items = {(int(one.tab) - 1, int(one.craft_number) - 1): str(one.internal_name) for one in self.recipes.as_list}
        for one in fact.crafted:
            key = (int(one.tab), int(one.recipe))
            crafted = items.get((int(one.after_tab), int(one.after)))
            if key in starts:
                continue
            if crafted is None:
                self.version.problem(f"anvil recipe {key} unlocks by crafting {one.after_tab}:{one.after}, which no recipe is")
                continue
            found[key].append(RecipeSource(kind=RecipeSourceKind.Crafting, reference=crafted))
        achievements = self.section(ACHIEVEMENTS)
        for earned in fact.achievements:
            at = int(earned.achievement)
            if at >= len(achievements):
                self.version.problem(f"anvil recipe unlock names achievement {at}, past RegAchieves")
                continue
            found[(int(earned.tab), int(earned.recipe))].append(
                RecipeSource(kind=RecipeSourceKind.Achievement, reference=str(achievements[at][0])))
        rows = self.version.section_records(SCENES) if self.version.has_section(SCENES) else []
        scenes = {whole(row["id"], f"{SCENES} id"): str(row.get("name") or "") for row in rows if row.get("id") is not None}
        for placed in fact.scenes:
            scene = scenes.get(int(placed.scene), "")
            if not scene:
                self.version.problem(f"anvil recipe unlock in scene {placed.scene}, which the scene table does not name")
                continue
            found[(int(placed.tab), int(placed.recipe))].append(RecipeSource(kind=RecipeSourceKind.Map, reference=scene))
