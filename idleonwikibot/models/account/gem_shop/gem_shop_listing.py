"""GemShopListing."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import Count, DisplayText, MaybeNumeric, Numeric
from idleonwikibot.models.cards.card_packs.card_pack_odds import CardPackSummary


class GemShopListing(Model):
    """One purchase the gem shop sells (`GemShopItem`), numbered in the order the shop draws them.

    ``limit`` is how many times it can be bought, None where the shop writes its sentinel for no limit;
    ``item_id`` the id of the item handed over, None for one of the shop's own services.
    """

    order: Count
    item: str
    shop_name: DisplayText
    description: DisplayText
    cost: Numeric
    purchase_index: MaybeNumeric
    quantity: Count
    cost_increment: Numeric
    tab: str
    section: str
    slot: int
    item_id: str | None
    limit: Count | None
    #: The card pack it sells, in sum, where it is a pack the inventory opens.
    pack: CardPackSummary | None = None

    class Meta:
        hide = ("item_id", "order", "purchase_index", "slot")
        costs = (Cost(
            formula="{cost} + {cost_increment} * L", currency="Gems", levels="limit", label="Price",
        ),)
