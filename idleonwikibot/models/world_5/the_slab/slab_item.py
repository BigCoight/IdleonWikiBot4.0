"""One item's place in the Picture Book's fixed ordering."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, ShippedName


class SlabItem(Model):
    """An item and the position the slab lists it at.

    `SlabItemSort` is a flat list of internal names and nothing else: the whole
    content of a row is that the item is the *n*th. Wrapping the name in a
    quantity-less component puts an `{item: {item: "Copper"}}` tree in the export
    to carry one string.

    All 1,925 names are distinct on 1.20a, so the ordered and keyed views hold
    the same rows; a repeat introduced later is reported rather than absorbed.
    """

    order: Count
    internal_name: str
    #: The item's shipped name -- `Copper` is `Copper Ore`.
    display_name: ShippedName = None

    class Meta:
        match_on = "internal_name"
        hide = ("internal_name", "order")

    def render(self) -> str:
        return f"{self.order}: {self.display_name or self.internal_name}"
