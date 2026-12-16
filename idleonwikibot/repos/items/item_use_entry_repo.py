"""Every use of every item, one row each, in each item's order."""

from __future__ import annotations

from idleonwikibot.models.items.uses import ItemUseEntry
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_usage_repo import ItemUsageRepo


class ItemUseEntryRepo(Repository[ItemUseEntry]):
    """`ItemUsageRepo`'s uses, one row each, keyed ``<item>:<n>``: an item's uses in its order, from 1."""

    place = Place("Items", plumbing=True)

    uses: ItemUsageRepo

    def build(self) -> None:
        for item, held in self.uses.items():
            for at, one in enumerate(held.uses, start=1):
                self.add(f"{item}:{at}", ItemUseEntry(item=item, ordering=at, use=one))
