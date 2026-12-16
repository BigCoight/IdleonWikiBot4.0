"""Every item as a table without nesting holds it."""

from __future__ import annotations

from idleonwikibot.models.items.item_entry import ItemEntry
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo


class ItemEntryRepo(Repository[ItemEntry]):
    """`ItemRepo`'s items, in its order, each as its plain fields (`ItemEntry`); an item with no block of its
    kind is reported and left out, and an item the game names by a filler (`DisplayNameRepo.filler_items`)
    is left out."""

    place = Place("Items", plumbing=True)

    every: ItemRepo
    names: DisplayNameRepo

    def build(self) -> None:
        fillers = self.names.filler_items()
        for key, one in self.every.items():
            if key in fillers:
                continue
            if one.specific is None:
                self.version.problem(f"{key}: an item with no block of its kind is left out")
                continue
            self.add(key, ItemEntry(internal_name=key, slab_order=one.slab_order, specific=one.specific))
