"""What an item costs to craft, and what that cost expands to."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.types import Count, ShippedName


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

    **No ``recipeFrom`` list of sources.** Only `ItemRepo` can fill one in, so
    on a recipe it is empty in every row -- and an always-blank field reads as
    "this recipe has no source" instead of "nobody has looked yet". Sources come
    from `ItemSourceRepo`.
    """

    internal_name: str
    components: list[Component]
    #: The crafted item's shipped name -- `Copper` is `Copper Ore`.
    display_name: ShippedName = None

    #: None past the end of the tab's `ItemToCraftEXP` list: the game reads the level at the
    #: recipe's own position and holds none there.
    level_req_to_craft: Count | None = None
    exp_given: Count | None = None

    #: Position within the anvil tab, from 1, as the game lays it out.
    craft_number: Count
    #: Anvil tab, from 1.
    tab: Count

    #: What the raw materials for one craft are worth, summed from ``totals``.
    #: Items with no definition contribute nothing rather than raising: a recipe
    #: costing something the item tables do not describe is still a real recipe.
    sell_price: Count = 0

    detailed_recipe: DetailedRecipe | None = None

    #: Whether the build defines the item the recipe makes. A recipe for an item
    #: the item tables do not hold yet (a tab listed ahead of its items) is kept,
    #: and left off the changelog and the Anvil tables until the item is defined.
    defined: bool = True

    class Meta:
        match_on = "internal_name"
        hide = ("internal_name", "defined")

    def render(self) -> str:
        cost = ", ".join(part.render() for part in self.components)
        return f"{self.internal_name}: {cost}"
