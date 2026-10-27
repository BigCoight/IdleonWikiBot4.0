"""One thing reading a Birthday Card can drop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class BirthdayCardDrop(Model):
    """One drop of a read Birthday Card, and its chance.

    A drop is an item and how many, or an anvil recipe: the game drops a recipe
    as ``SmithingRecipes<tab>`` with the recipe's place passed beside it, so a
    recipe drop names the item the recipe crafts in :attr:`recipe` and leaves
    :attr:`quantity` empty.
    """

    #: Its place in the code's roll, from 0.
    index: Count
    #: The item dropped, or the recipe's drop item (``SmithingRecipes1``).
    item: str
    #: How many, for an item; None for a recipe.
    quantity: Numeric | None = None
    #: The item the dropped recipe crafts.
    recipe: str | None = None
    #: From 0 to 1.
    chance: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return self.recipe or self.item
