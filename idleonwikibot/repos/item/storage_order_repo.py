"""The order inventory bags and storage chests are listed in."""

from __future__ import annotations

from idleonwikibot.models.item.storage_order import StorageOrder
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.names import NameSource

#: Which groups of ``PlayerCapacities`` hold orderings. The section has three:
#: 0 is the inventory bags, 1 the storage chests, and 2 is the material-bag
#: capacity ladder -- 16- and 17-column rows of numbers that have nothing to do
#: with ordering. 3.0 read the first two by index and never said why; naming them
#: means the third being picked up by accident is not possible.
ORDERED_GROUPS = (0, 1)


class StorageOrderRepo(Repository[StorageOrder]):
    """Bag and chest ordering, keyed by the bag's internal name.

    3.0 filed this under Misc. It is kept with the items because its only reader
    is the item that grants the bag, and the key is that item's internal name.
    """

    sections = ("PlayerCapacities",)
    category = "Item"
    ts_keyed = True
    names_from = NameSource.ITEM

    def build(self) -> None:
        groups = self.section()
        for group in ORDERED_GROUPS:
            if group >= len(groups):
                self.version.problem(
                    f"PlayerCapacities has {len(groups)} group(s); expected an "
                    f"ordering at [{group}]"
                )
                continue
            for index, raw in enumerate(groups[group]):
                try:
                    entry = StorageOrder.from_row(raw)
                except ValueError as error:
                    self.version.problem(
                        f"PlayerCapacities[{group}][{index}]: {error}"
                    )
                    continue
                self.add(entry.bag, entry)
