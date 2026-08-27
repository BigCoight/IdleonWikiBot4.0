"""Every item, joined to everything the game says about it."""

from __future__ import annotations

from idleonwikibot.models.item.item import Item
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.item.item_set_repo import ItemSetRepo
from idleonwikibot.repos.item.recipe_repo import RecipeRepo
from idleonwikibot.repos.item.source_repo import SourceRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.world5.slab_item_sort_repo import SlabItemSortRepo


class ItemRepo(Repository[Item]):
    """One entry per item the game defines, keyed by internal name.

    The last aggregator and the one everything else waited on: decision 78
    measured it as 14 repositories away through its whole closure, and this is
    the far side of that.

    Every item gets a row, including the ones nothing gives out -- an item with
    no sources is the ordinary case, and a reader looking one up needs to find
    it rather than an absence. `SourceRepo` holds only the 1,736 that come from
    somewhere, which is why the join is this way round.

    No `notes` and no wiki `itemSet`: both come from repositories decision 3
    drops, and decision 56 records the absence on the row rather than filling it
    with a blank.
    """

    sections = ()
    category = "Item"
    names_from = NameSource.ITEM

    details: ItemDetailRepo
    recipes: RecipeRepo
    sources: SourceRepo
    sets: ItemSetRepo
    slab: SlabItemSortRepo

    def build(self) -> None:
        for name, _ in self.details.items():
            found = self.sources.get(name)
            in_set = self.sets.get(name)
            place = self.slab.get(name)
            self.add(
                name,
                Item(
                    internal_name=name,
                    recipe=self.recipes.get(name),
                    sources=found.sources if found else [],
                    set_name=in_set.set_name if in_set else "",
                    slab_order=place.order if place else None,
                ),
            )
