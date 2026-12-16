"""``Module:Gemshop/data.json``: what the gem shop sells, one row each (`GemShopListingRepo`).

The slots the shop does not sell are left out; ``slot`` keeps each purchase's place in its section, so
a slot the game fills in a later build is drawn where the game draws it. A section is queried by
``sectionKey``, not by its name: ``Dailies N' Resets`` carries an apostrophe, which ends a Cargo query's
string early.

``itemDisplayName`` is the item's own name, empty for one of the shop's own services (gem bundles, daily
resets, chat rings): their ids resolve to a placeholder shared across the block, so a page falls back to
the purchase's own name. A purchase whose price climbs carries ``costFormula``: the price of the next
purchase with ``L`` bought, in the calculator gadget's language. A card pack's description is the game's
text, then its summary from the pack's code, labelled; the summary alone where the game's text is a
placeholder.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.card_pack_words import summary_of
from idleonwikibot.core.wiki.cost_formula import gem_cost_formula
from idleonwikibot.core.wiki.readouts import says
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import blank_if_none, capitalised, name_key, with_added
from idleonwikibot.repos.account.gem_shop import index as gem_shop

#: What the shop's text field holds for a pack it gives no text: Eternal, Galaxy, Smolderin and
#: Spirit. Not a description.
NO_TEXT = "Blah"

#: The label on a description the bot computed rather than read.
FROM_CODE = "''From the pack's code:'' "


class PurchaseShown(d.Shown[gem_shop.GemShopListing]):
    """A purchase as the page reads it: its names and keys, its words and readout, and its cost formula."""

    name: str
    name_key: str
    item_display_name: str
    section_key: str
    description: str
    total_bonus: str
    cost_formula: str | None = None

    @classmethod
    def of(cls, one: gem_shop.GemShopListing, source: Source, **given: object) -> PurchaseShown:
        name = capitalised(one.shop_name)
        text, readout = says(one.description)
        return super().of(
            one, source, name=name, name_key=name_key(name),
            item_display_name=blank_if_none(source.item_named(one.item_id)), section_key=name_key(one.section),
            description=with_added(text, summary_of(one.pack), FROM_CODE, NO_TEXT), total_bonus=readout,
            cost_formula=gem_cost_formula(one.cost, one.cost_increment))


class Gemshop(d.Subject):
    """Every purchase of the gem shop as a data-only table: ``Module:Gemshop`` draws it."""

    place = d.Place("Gem Shop")

    purchasables = d.Table(gem_shop.GemShopListingRepo, key="order", row=PurchaseShown, notes=False,
                           names={"item": "internalName", "limit": "maxPurchases", "purchase_index": "no"},
                           hidden=("shop_name", "item_id", "pack"))
