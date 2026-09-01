"""One item, joined to everything the game says about it."""

from __future__ import annotations

from pydantic import SerializeAsAny

from idleonwikibot.models.base import Model
from idleonwikibot.models.item.item_detail import ItemDetail
from idleonwikibot.models.item.recipe import Recipe
from idleonwikibot.models.item.source import Source
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.types import Count, ShippedName


class Item(Model):
    """An item: what it is, what it does, and everything it is joined to.

    **Three tables describe an item and this carries all three.** `ItemDetail` is
    the common block every definition has -- price, type, craft level.
    :attr:`specific` is the rest of the definition, read as one of twenty models
    chosen by the item's kind, so an armour piece has its stats and a food its
    description lines. The remaining fields are the joins: the recipe, the
    sources, the set, the Picture Book position.

    Each part is embedded whole rather than flattened, so a field never has to
    be traced back to which table it came from -- and because the two tables
    **disagree**. `ItemDetailRepo` and `SpecificItemRepo` differ on 280 display
    names and 128 types, and flattening would force one answer onto both. Every
    one of the 280 is a card, where the common block holds the game's own
    `DONTFILL` marker and the specific block resolves the real name; the 128 are
    narrower types, `Combat Stamp` against `Stamp`. **:attr:`specific` is the
    better answer in both cases**, and :attr:`display_name` here is resolved
    from the item namespace rather than copied from either.

    `ItemDetailRepo` and `SpecificItemRepo` are still published on their own.

    It is built **without `notes` and without the wiki `itemSet`**, because both
    come from repositories this project does not port. The absence is on the row
    -- there is no field for them -- rather than filled with an empty value.
    """

    internal_name: str
    display_name: ShippedName = None

    #: The common block every item definition carries.
    detail: ItemDetail | None = None
    #: The rest of the definition, as the specific kind of thing this is: an
    #: armour piece's stats, a stamp's bonus block, a food's description lines.
    #:
    #: **`SerializeAsAny` is what makes that true and it is not decoration.**
    #: `SpecificItemRepo` builds one of twenty models per row, and pydantic
    #: serialises a field to its *declared* type -- so without this a stamp
    #: embedded here publishes five fields and drops its bonus, its id and its
    #: whole stamp block, silently, with the row count still right.
    #:
    #: Annotating the union of all twenty instead was tried and is worse: smart
    #: matching validated 151 rows as the wrong member -- stamps arriving as
    #: descriptions -- which loses the same fields and additionally lies about
    #: what the row is.
    #:
    #: **The JSON is complete and the TypeScript type is not.** The interface
    #: says `BaseItemModel`, so a consumer typed against it cannot reach
    #: `stampData` even though the value is there. `SpecificItemRepo` publishes
    #: the same rows with a union of all twenty and is the one to import when
    #: the specific block is what a consumer wants typed; this field is for
    #: reading an item whole.
    specific: SerializeAsAny[BaseItem] | None = None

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

    def render(self) -> str:
        return str(self.display_name or self.internal_name)
