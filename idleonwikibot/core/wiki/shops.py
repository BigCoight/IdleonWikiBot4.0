"""The two shops that get a page of their own: the gem shop and the slab.

Both are a single page listing everything, rather than a page per thing, which
is why they are together: what they have in common is being a catalogue.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.account.gem_shop.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.repos.world_5.the_slab.slab_item_order_repo import SlabItemOrderRepo


def gem_shop(source: Source) -> list[tuple[str, str]]:
    """Everything the gem shop sells, one template call per row.

    The row's own name is the game's -- ``Quest90`` -- and is kept beside the
    two display names, because it is what a purchase is recorded against.
    """
    rows = [
        template.block(
            "GemshopData",
            [
                ("section", entry.section),
                ("name", entry.item),
                ("mtxName", entry.shop_name),
                ("itemDisplayName", source.item_name(entry.item)),
                ("description", entry.description),
                ("cost", entry.cost),
                ("maxPurchases", entry.max_purchases),
                ("costIncrement", entry.cost_increment),
            ],
        )
        for _key, entry in source.repo(GemShopItemRepo).items()
    ]
    return [("GemShopItemRepo", "".join(rows))]


def slab(source: Source) -> list[tuple[str, str]]:
    """Every item the Picture Book lists, in the order it lists them.

    Not a template call at all -- one line of comma-separated names, which is
    what the page's own script reads. The order is the whole content: the names
    are elsewhere on the wiki and the sequence is not.
    """
    names = [
        str(entry.display_name or entry.internal_name)
        for _key, entry in source.repo(SlabItemOrderRepo).items()
    ]
    return [("SlabItemOrderRepo", ",".join(names))]
