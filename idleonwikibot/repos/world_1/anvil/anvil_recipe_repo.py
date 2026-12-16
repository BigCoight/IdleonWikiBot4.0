"""Anvil recipes, and their expansion down to raw materials."""

from __future__ import annotations

from idleonwikibot.models._core.common.component import Component, component_for
from idleonwikibot.models._core.plain_values import TextRows, Texts, values_of, whole_of
from idleonwikibot.models.world_1.anvil.recipe import (
    DetailedComponent,
    DetailedRecipe,
    Recipe,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo


class AnvilRecipeRepo(Repository[Recipe]):
    """Every anvil recipe, keyed by the item it produces.

    Three sections read side by side, all shaped tab-by-recipe and joined only by
    position: `ItemToCraftNAME` gives the item, `ItemToCraftCostTYPE` the
    ingredients, `ItemToCraftEXP` the level requirement and experience. A tab
    whose three arrays are not the same length would silently pair a recipe with
    the wrong cost, so the widths are checked rather than zipped over blindly.
    """

    names = Section(Texts, "ItemToCraftNAME")
    costs = Section(TextRows, "ItemToCraftCostTYPE", grouped=True)
    levels = Section(Texts, "ItemToCraftEXP", grouped=True)
    place = Place("Anvil")
    ts_keyed = True
    names_from = NameSource.ITEM

    details: ItemDetailRepo

    def build(self) -> None:
        names, costs, levels = self.names, self.costs, self.levels
        if not len(names) == len(costs) == len(levels):
            self.version.problem(
                f"The recipe sections disagree on how many anvil tabs there are: "
                f"names {len(names)}, costs {len(costs)}, levels {len(levels)}"
            )
        for tab in range(min(len(names), len(costs), len(levels))):
            if tab in names:
                self._build_tab(tab, names[tab].values, values_of(costs[tab].rows),
                                values_of(levels[tab].rows))

        # Expansion is a second pass because a recipe's ingredients are very
        # often other recipes, and a recipe declared in tab 1 can be made of one
        # declared in tab 5. Expanding in one pass would read half-built rows.
        for _, recipe in self.items():
            self._expand(recipe, ())

    def _build_tab(
        self,
        tab: int,
        names: list[str],
        costs: list[list[list[str]]],
        levels: list[list[str]],
    ) -> None:
        if len(names) != len(costs):
            self.version.problem(
                f"Anvil tab {tab + 1} has {len(names)} name(s) and {len(costs)} cost(s); reading the shorter"
            )
        count = min(len(names), len(costs))
        if len(levels) < count:
            # The game reads `ItemToCraftEXP[tab][index][0]` at the recipe's own position, so a
            # recipe past the level list's end has no level in the game either.
            self.version.problem(
                f"Anvil tab {tab + 1} has {count} recipe(s) and {len(levels)} level(s); "
                f"recipes {len(levels) + 1}..{count} have no level or EXP"
            )
        for index in range(count):
            level = levels[index] if index < len(levels) else ["", ""]
            if len(level) < 2:
                self.version.problem(
                    f"ItemToCraftEXP[{tab}][{index}] has {len(level)} column(s), "
                    f"expected a level and an experience value"
                )
                continue
            try:
                # The level columns arrive as the strings the game wrote them as.
                recipe = Recipe(
                    internal_name=names[index],
                    level_req_to_craft=whole_of(level[0]) if level[0] else None,
                    exp_given=whole_of(level[1]) if level[1] else None,
                    craft_number=index + 1,
                    tab=tab + 1,
                    defined=self.details.get(names[index]) is not None,
                    components=[
                        component_for(part, quantity)
                        for part, quantity in costs[index]
                    ],
                )
            except ValueError as error:
                self.version.problem(f"recipe {names[index]!r}: {error}")
                continue
            self.add(recipe.internal_name, recipe)

    # ------------------------------------------------------------------
    # Expansion
    # ------------------------------------------------------------------

    def _expand(self, recipe: Recipe, chain: tuple[str, ...]) -> DetailedRecipe:
        """Expand one recipe through every sub-recipe, memoised on the row.

        ``chain`` is the path taken to get here, and it is what stops a cycle.
        Stopping instead on a recipe named ``FillerMaterial`` stops on a name the
        game no longer ships, and a genuine loop then recurses until the
        interpreter gives up. Recording the chain as a problem says which
        recipes are involved.
        """
        if recipe.detailed_recipe is not None:
            return recipe.detailed_recipe

        steps: list[DetailedComponent] = []
        here = (*chain, recipe.internal_name)
        for part in recipe.components:
            steps.append(
                DetailedComponent(indent=0, item=part.item, quantity=part.quantity)
            )
            sub = self.get(part.item)
            if sub is None:
                continue
            if part.item in here:
                self.version.problem(
                    "Recipe loop, expanded no further: "
                    + " -> ".join((*here, part.item))
                )
                continue
            for step in self._expand(sub, here).steps:
                steps.append(
                    DetailedComponent(
                        indent=step.indent + 1,
                        item=step.item,
                        quantity=part.quantity * step.quantity,
                    )
                )

        detailed = DetailedRecipe(steps=steps, totals=self._totals(recipe, here))
        recipe.detailed_recipe = detailed
        recipe.sell_price = self._raw_material_value(detailed.totals)
        return detailed

    def _totals(self, recipe: Recipe, chain: tuple[str, ...]) -> list[Component]:
        """Everything a craft needs, collapsed to one line per raw material.

        Breadth-first rather than reading ``steps``, because ``steps`` keeps a
        material that appears at two depths as two lines and this has to keep it
        as one.

        Each queued part carries the recipes above it, and a part already among
        them is counted as a raw material -- the same stop ``_expand`` makes. A
        check against ``chain`` alone misses a loop below the top recipe, and
        the queue then grows without end: `FillerMaterial` is an ingredient of
        itself in the 6 July 2025 build.
        """
        gathered: dict[str, int] = {}
        queue = [(part, chain) for part in recipe.components]
        while queue:
            part, above = queue.pop(0)
            sub = self.get(part.item)
            if sub is None or part.item in above:
                gathered[part.item] = gathered.get(part.item, 0) + part.quantity
                continue
            queue.extend(
                (
                    Component(
                        item=inner.item,
                        quantity=inner.quantity * part.quantity,
                        kind=inner.kind,
                    ),
                    (*above, part.item),
                )
                for inner in sub.components
            )
        return [
            Component(item=item, quantity=quantity)
            for item, quantity in gathered.items()
        ]

    def _raw_material_value(self, totals: list[Component]) -> int:
        return sum(
            detail.sell_price * part.quantity
            for part in totals
            if (detail := self.details.get(part.item)) is not None
        )
