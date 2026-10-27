"""What the item coupons give."""

from __future__ import annotations

from idleonwikibot.models.items.item_coupon import ItemCoupon
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: Each coupon and the `RANDOlist` entry it picks from, by the entry's name in
#: `overrides/tables/randolist.toml`.
COUPONS = (("ItemsCoupon1", "resource_bag1"), ("ItemsCoupon2", "resource_bag2"))


class ItemCouponRepo(Repository[ItemCoupon]):
    """`RANDOlist[40]` and `[41]` as item-and-quantity pairs, keyed ``coupon:index``.

    Using `ItemsCoupon1` gives pair `n` of `RANDOlist[40]`, and `ItemsCoupon2`
    pair `n` of `RANDOlist[41]`, with `n` drawn over the pairs of
    `RANDOlist[40]` for both: while the two lists are the same length each pair
    has the same chance. Lists of different lengths are reported.
    """

    sections = ("RANDOlist",)
    place = Place("Items")

    rando: RandoListRepo

    def build(self) -> None:
        lengths = set()
        for coupon, listing in COUPONS:
            entry = self.rando.get(listing)
            if entry is None:
                self.version.problem(f"RANDOlist has no entry named {listing!r}")
                continue
            values = list(entry.elements)
            lengths.add(len(values))
            for index in range(len(values) // 2):
                try:
                    # The list holds strings; validation reads the quantity.
                    row = ItemCoupon.model_validate(
                        {
                            "coupon": coupon,
                            "index": index,
                            "item": values[2 * index],
                            "quantity": values[2 * index + 1],
                        }
                    )
                except ValueError as error:
                    self.version.problem(f"{listing} pair {index}: {error}")
                    continue
                self.add(f"{coupon}:{index}", row)
        if len(lengths) > 1:
            self.version.problem(
                f"The coupon lists hold {sorted(lengths)} values; ItemsCoupon2 draws "
                f"over ItemsCoupon1's length"
            )
