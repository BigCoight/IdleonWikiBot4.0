"""The extra equip-time line seven items carry."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import TextsByKey
from idleonwikibot.models.items.item_equip_note import ItemEquipNote
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class ItemEquipNoteRepo(Repository[ItemEquipNote]):
    """`ItemEquipDesc`, keyed by the item's internal name.

    The section is a mapping of internal name to text, so the keys are the
    game's own ids and are read rather than counted.

    Named from the item namespace and never the monster one: 52 ids exist in
    both and mean different things in each, so a fallback would name an item
    after a monster on data that looks perfectly well behaved.
    """

    notes = Section(TextsByKey, "ItemEquipDesc", one=True)
    place = Place("Items")
    names_from = NameSource.ITEM

    def build(self) -> None:
        for item, note in self.notes.values.items():
            self.add(item, ItemEquipNote(item=item, note=note))
