"""Every way the game gives out an item, one row each, in each item's order."""

from __future__ import annotations

from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models.items.item_source import ItemSource
from idleonwikibot.models.items.item_source_entry import ItemSourceEntry
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.items.item_source_repo import ItemSourceRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo

#: The kinds left out: a code grant names the handler that gave the item, which tells a reader nothing.
LEFT_OUT = frozenset({SourceKind.Code})


class ItemSourceEntryRepo(Repository[ItemSourceEntry]):
    """`ItemSourceRepo`'s sources, one row each, keyed ``<item>:<n>``: an item's sources in its order from 1, a
    card's own monster's drop first, code grants left out before numbering; an item the game names by a filler
    (`DisplayNameRepo.filler_items`) is left out."""

    place = Place("Items", plumbing=True)

    sources: ItemSourceRepo
    cards: CardRepo
    names: DisplayNameRepo

    def build(self) -> None:
        fillers = self.names.filler_items()
        for item, held in self.sources.items():
            if item in fillers:
                continue
            kept = [one for one in held.sources if one.kind not in LEFT_OUT]
            for at, one in enumerate(self._own_monster_first(item, kept), start=1):
                self.add(f"{item}:{at}", ItemSourceEntry(item=item, ordering=at, source=one))

    def _own_monster_first(self, item: str, held: list[ItemSource]) -> list[ItemSource]:
        """A card's sources with its own monster's drop first, the rest in order."""
        card = self.cards.get(item.removeprefix("Cards")) if item.startswith("Cards") else None
        if card is None:
            return held
        own = [one.kind == SourceKind.Drop and one.reference == card.monster for one in held]
        return [one for one, first in zip(held, own, strict=True) if first] + [
            one for one, first in zip(held, own, strict=True) if not first]
