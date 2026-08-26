"""One item's place in the Picture Book's fixed ordering."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, ShippedName


class SlabItem(Model):
    """An item and the position the slab lists it at.

    `SlabItemSort` is a flat list of internal names and nothing else: the whole
    content of a row is that the item is the *n*th. 3.0 wrapped the name in a
    quantity-less component, which put an `{item: {item: "Copper"}}` tree in the
    export to carry one string.

    All 1,925 names are distinct on 1.20a, so the ordered and keyed views hold
    the same rows; a repeat introduced later is reported rather than absorbed.
    """

    order: Count
    internal_name: str
    #: The item's shipped name -- `Copper` is `Copper Ore` (decision 109).
    display_name: ShippedName = None

    class Meta:
        match_on = "internal_name"

    def render(self) -> str:
        return f"{self.order}: {self.display_name or self.internal_name}"
