"""The extra line an item shows when it is equipped."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText, ShippedName


class ItemEquipNote(Model):
    """A second description the game shows for one item, beyond its own.

    Seven items have one. This is not the item's description -- ``ItemDetail``
    already carries that -- but an extra line the game keeps in a table of its
    own, so an item with no entry here is an item with nothing extra to say.

    ``item`` is the internal name; ``display_name`` is the game's own word for
    it, resolved from the item definitions and ``None`` where it ships none.
    """

    item: str
    note: DisplayText
    display_name: ShippedName = None

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.display_name or self.item}: {self.note}"
