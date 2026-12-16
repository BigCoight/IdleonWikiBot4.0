"""Every item, joined to everything the game says about it."""

from __future__ import annotations

from idleonwikibot.models.items.item import Item
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.equipment_sets.equipment_set_member_repo import (
    EquipmentSetMemberRepo,
)
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.items.item_source_repo import ItemSourceRepo
from idleonwikibot.repos.items.specific_item_repo import SpecificItemRepo
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.world_5.the_slab.slab_item_order_repo import SlabItemOrderRepo


class ItemRepo(Repository[Item]):
    """One entry per item the game defines, keyed by internal name.

    The last aggregator and the one everything else waits on: 14 repositories
    away through its whole closure.

    Every item gets a row, including the ones nothing gives out -- an item with
    no sources is the ordinary case, and a reader looking one up needs to find
    it rather than an absence. `ItemSourceRepo` holds only the 1,736 that come from
    somewhere, which is why the join is this way round.

    No `notes` and no wiki `itemSet`: both come from repositories this project
    does not port, and the absence is recorded on the row rather than filled
    with a blank.

    **One of three repositories over the same 2,461 items, and the joins are all
    it holds.** What an item *is* lives in the other two: `ItemDetailRepo` has the
    common block the game ships -- price, type, craft level -- and
    `SpecificItemRepo` has the block that depends on what kind of thing it is,
    an armour piece's stats or a stamp's bonus. All three key by the internal
    name. The wiki's item page joins this repository to `SpecificItemRepo` for
    exactly that reason.
    """

    sections = ()
    place = Place("Items")
    names_from = NameSource.ITEM

    details: ItemDetailRepo
    specific: SpecificItemRepo
    recipes: AnvilRecipeRepo
    sources: ItemSourceRepo
    #: None for a build older than equipment sets: its items are in no set.
    sets: EquipmentSetMemberRepo | None
    #: None for a build older than this table; see `Repository.optional_dependencies`.
    slab: SlabItemOrderRepo | None

    def build(self) -> None:
        for name, _ in self.details.items():
            found = self.sources.get(name)
            # `EquipmentSetMemberRepo` is keyed by set and item together, because two
            # items are in more than one set. The item carries the first, which
            # is the only one for 187 of the 189 in a set at all; a page wanting
            # every membership queries the table.
            memberships = self.sets.for_item(name) if self.sets else []
            in_set = memberships[0] if memberships else None
            place = self.slab.get(name) if self.slab else None
            self.add(
                name,
                Item(
                    internal_name=name,
                    specific=self.specific.get(name),
                    recipe=self.recipes.get(name),
                    sources=found.sources if found else [],
                    item_set=in_set,
                    # The Slab numbers its items from 1; the section's
                    # position counts from 0.
                    slab_order=place.order + 1 if place else None,
                ),
            )

    def cost_item(self, prefix: str, cost_type: float) -> dict[str, str]:
        """The item an upgrade costs, named ``<prefix><cost type>``: its id and the game's name for it."""
        item_id = f"{prefix}{int(cost_type)}"
        item = self.get(item_id)
        return {"id": item_id, "name": str(item.display_name) if item is not None and item.display_name else item_id}
