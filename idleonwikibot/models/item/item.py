"""One item, joined to everything the game says about it."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.item.recipe import Recipe
from idleonwikibot.models.item.source import Source
from idleonwikibot.models.types import Count, ShippedName


class Item(Model):
    """An item, with its recipe, its sources and the set it belongs to.

    An aggregator, built as a real repository rather than leaving the join to
    whoever reads the export, so what an item *is* is decided where it can fail
    loudly.

    It is built **without `notes` and without the wiki `itemSet`**, because both
    come from repositories this project does not port. The absence is on the row
    -- there is no field for them -- rather than filled with an empty value.
    """

    internal_name: str
    display_name: ShippedName = None

    #: How to craft it, where the anvil can.
    recipe: Recipe | None = None
    #: Everywhere it comes from.
    sources: list[Source] = []
    #: The set its display name puts it in, from `ItemSetRepo`.
    set_name: str = ""
    #: Where the Picture Book lists it.
    slab_order: Count | None = None

    class Meta:
        match_on = "internal_name"
        #: Where the Picture Book lists it -- a position in a menu, and the one
        #: field of this row that no patch note is about. Inserting a single
        #: item renumbers every item after it: 1,514 of 1.19 -> 1.20a's changed
        #: rows were that and nothing else. `SlabItemSortRepo`, which is that
        #: number and two names, has no page for the same reason.
        hide = ("slab_order",)

    def render(self) -> str:
        return str(self.display_name or self.internal_name)
