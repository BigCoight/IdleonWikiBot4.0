"""What an item costs to craft, and what that cost expands to."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.common.component import Component
from idleonwikibot.models.types import Count, ShippedName


class DetailedComponent(Model):
    """One line of a recipe expanded down to its raw materials.

    ``indent`` is how deep the line sits: 0 is an ingredient of the recipe
    itself, 1 is an ingredient of that ingredient, and so on. The quantity is
    already multiplied through, so a line reads as the number actually needed
    rather than the number per unit.
    """

    indent: Count
    item: str
    quantity: Count

    class Meta:
        leaf = True
        match_on = "item"

    def render(self) -> str:
        return f"{'  ' * self.indent}{self.quantity}x {self.item}"


class DetailedRecipe(Model):
    """A recipe expanded through every sub-recipe it depends on.

    Two views of the same expansion. ``steps`` keeps the tree, indented, which is
    what the wiki shows as a breakdown; ``totals`` collapses it to one line per
    raw material, which is what a player actually has to go and gather.
    """

    steps: list[DetailedComponent]
    totals: list[Component] = []

    def render(self) -> str:
        return "; ".join(part.render() for part in self.totals)


class Recipe(Model):
    """One anvil recipe.

    The three sections that make this up are parallel arrays -- names, costs and
    level requirements, each shaped tab-by-recipe -- and nothing joins them
    except position. That is also why ``tab`` and ``craft_number`` are recorded:
    they are the only identity a recipe has beyond the item it produces, and the
    wiki lays the anvil out by them.

    3.0 also carried a ``recipeFrom`` list of sources, which was empty in every
    row of `RecipeRepo.json` because only `ItemRepo` ever filled it in. It is
    left out rather than exported empty: an always-blank field reads as "this
    recipe has no source" instead of "nobody has looked yet". It comes back with
    `SourceRepo` (decision 78).
    """

    internal_name: str
    components: list[Component]
    #: The crafted item's shipped name -- `Copper` is `Copper Ore`.
    display_name: ShippedName = None

    level_req_to_craft: Count
    exp_given: Count

    #: Position within the anvil tab, from 1, as the game lays it out.
    craft_number: Count
    #: Anvil tab, from 1.
    tab: Count

    #: What the raw materials for one craft are worth, summed from ``totals``.
    #: Items with no definition contribute nothing rather than raising: a recipe
    #: costing something the item tables do not describe is still a real recipe.
    sell_price: Count = 0

    detailed_recipe: DetailedRecipe | None = None

    class Meta:
        match_on = "internal_name"

    def render(self) -> str:
        cost = ", ".join(part.render() for part in self.components)
        return f"{self.internal_name}: {cost}"
