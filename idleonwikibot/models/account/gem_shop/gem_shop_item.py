"""One thing the gem shop sells."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import TermKey, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, MaybeNumeric

#: The shop's own name on a slot it draws nothing in.
EMPTY_SLOT = "NAME_OF_ITEM"

#: What the shop writes where a slot names no item. On the 33 unfilled slots,
#: and on two that carry a name and a price but nothing to hand over.
NO_ITEM = "Blank"

#: Id prefixes the shop gives its own services (gem bundles, daily resets): they resolve in the item
#: data to a placeholder name shared across the block, not to an item.
SERVICE_IDS = ("GemP", "GemQ", "Pdaily")


def is_service(item: str) -> bool:
    """Whether the shop's id is one of its own services, or names no item (``Blank``)."""
    return item.startswith(SERVICE_IDS) or item == NO_ITEM


class GemShopItem(Model, WordsInDescription):
    """A purchasable, and which section of the shop sells it.

    The section is not on the row: `MTXinfo` is a grid of groups and lists, and
    a purchasable's place in that grid is the only thing that says which section
    it is in. The names come from `overrides/tables/gem_shop.toml`.
    """

    item: str = at(0)
    #: The shop's own name for the purchase, which is often not the item's.
    shop_name: DisplayText = at(1)
    description: DisplayText = at(2)
    #: `MaybeNumeric`: the shop's unwritten rows read `GemCostNum` where a
    #: price belongs, and a price of nothing is not a price of zero.
    cost: MaybeNumeric = at(3)
    #: Where the game counts this item's purchases: the shop shows *You have bought
    #: {count}/{max}* from it, and the price is `count * cost_increment + cost`.
    purchase_index: MaybeNumeric = at(4)
    max_purchases: Count = at(5)
    quantity: Count = at(6)
    cost_increment: MaybeNumeric = at(7)

    #: The shop tab the section sits on: Oddities, Usables or Bonuses.
    tab: str = ""
    #: The section that sells it, from `overrides/tables/gem_shop.toml`.
    section: str = ""
    #: Which slot of that section, counting from one.
    #:
    #: The shop is a grid of fixed-size lists and a purchasable's slot is where
    #: it is drawn. Carried so a slot the game fills later lands where the game
    #: puts it rather than at the end.
    slot: int = 0

    class Meta:
        width = 8
        match_on = "shop_name"
        kind = "section"
        hide = ("purchase_index", "slot")
        costs = (Cost(
            formula="{cost} + {cost_increment} * L", currency="Gems", levels="max_purchases", label="Price",
        ),)

    @property
    def sold(self) -> bool:
        """Whether the game actually sells this slot.

        Two ways a slot is not a purchase, and a slot has to clear both.

        **An unfilled slot.** The shop's lists are a fixed eight slots and the
        unused ones are shipped filled in: `NAME_OF_ITEM` for a name,
        `DESCRIPTION OF ITEM` for a description. 33 of the 144 slots are these.

        **A named slot holding no item.** Two slots carry a name, a price and
        `Blank` where the item goes: Cosmic Candy in Time Candy and the
        Deathblossom Pendant in Limited Specials. Neither is on offer -- the
        Time Candy panel draws four candies and four empty slots, and the
        wiki's own hand-written Limited Specials lists seven without the
        pendant. A row with no item is a slot being held, not a purchase.
        """
        return str(self.shop_name) != EMPTY_SLOT and str(self.item) != NO_ITEM

    def render(self) -> str:
        return f"{self.shop_name} ({self.cost})"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The row by its name as the game shows it."""
        return BonusFace(name=self.shop_name, text=text)

    def term_keys(self) -> list[tuple[TermKey, int | None]]:
        """The key a stat formula's term finds the row by: its ``purchase_index``."""
        return [] if self.purchase_index is None else [(self.purchase_index, None)]
