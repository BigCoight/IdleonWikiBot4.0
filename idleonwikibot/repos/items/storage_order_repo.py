"""The order inventory bags and storage chests are listed in."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.items.storage_order import StorageOrder
from idleonwikibot.overrides.constants.items import ORDERED_GROUPS
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place

#: Which groups of ``PlayerCapacities`` hold orderings. The section has three:
#: 0 is the inventory bags, 1 the storage chests, and 2 is the material-bag
#: capacity ladder -- 16- and 17-column rows of numbers that have nothing to do
#: with ordering. **Named rather than read by bare index**, so the third cannot
#: be picked up by accident.


class StorageOrderRepo(Repository[StorageOrder]):
    """Bag and chest ordering, keyed by the bag's internal name.

    Filed with the items rather than under Misc: its only reader is the item
    that grants the bag, and the key is that item's internal name.
    """

    capacity_groups = GroupedSection(Texts, "PlayerCapacities")
    place = Place("Items", plumbing=True)
    ts_keyed = True
    names_from = NameSource.ITEM

    def build(self) -> None:
        groups = self.capacity_groups
        for group in ORDERED_GROUPS:
            if group >= len(groups):
                self.version.problem(
                    f"PlayerCapacities has {len(groups)} group(s); expected an "
                    f"ordering at [{group}]"
                )
                continue
            for index, raw in groups[group].rows.items():
                try:
                    entry = StorageOrder.from_row(raw.values)
                except ValueError as error:
                    self.version.problem(
                        f"PlayerCapacities[{group}][{index}]: {error}"
                    )
                    continue
                self.add(entry.bag, entry)
