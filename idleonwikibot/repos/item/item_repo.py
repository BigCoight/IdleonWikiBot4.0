"""Every item, joined to everything the game says about it."""

from __future__ import annotations

from idleonwikibot.models.item.item import Item
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.item.item_set_repo import ItemSetRepo
from idleonwikibot.repos.item.recipe_repo import RecipeRepo
from idleonwikibot.repos.item.source_repo import SourceRepo
from idleonwikibot.repos.item.specific_item_repo import SpecificItemRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.world5.slab_item_sort_repo import SlabItemSortRepo


class ItemRepo(Repository[Item]):
    """One entry per item the game defines, keyed by internal name.

    The last aggregator and the one everything else waits on: 14 repositories
    away through its whole closure.

    Every item gets a row, including the ones nothing gives out -- an item with
    no sources is the ordinary case, and a reader looking one up needs to find
    it rather than an absence. `SourceRepo` holds only the 1,736 that come from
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
    category = "Item"
    #: Keyed by item internal names. `names_from` is deliberately unset, for the
    #: reason `SpecificItemRepo` unsets it: the hook resolves through
    #: `ItemDetailRepo`, and where those two disagree about a name the specific
    #: one is the answer. Setting it here published the *other* one -- 283 rows,
    #: 280 of them a card called `DONTFILL`. The name is taken from the specific
    #: row below instead, so one repository decides what an item is called.
    keys_are = NameSource.ITEM

    details: ItemDetailRepo
    specific: SpecificItemRepo
    recipes: RecipeRepo
    sources: SourceRepo
    sets: ItemSetRepo
    slab: SlabItemSortRepo

    def build(self) -> None:
        for name, _ in self.details.items():
            found = self.sources.get(name)
            in_set = self.sets.get(name)
            place = self.slab.get(name)
            kind = self.specific.get(name)
            self.add(
                name,
                Item(
                    internal_name=name,
                    display_name=kind.display_name if kind else None,
                    specific=kind,
                    recipe=self.recipes.get(name),
                    sources=found.sources if found else [],
                    item_set=in_set,
                    slab_order=place.order if place else None,
                ),
            )
