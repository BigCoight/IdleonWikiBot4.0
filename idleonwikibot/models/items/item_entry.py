"""An item as a table without nesting holds it."""

from __future__ import annotations

from pydantic import Field, SerializeAsAny

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value
from idleonwikibot.models._core.flat_row import filled
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.items.base_item import BaseItem
from idleonwikibot.models.items.desc_item import DescItem

#: The fields of an item's block that are not the row's own: its id and type (written apart), its name, a
#: card's, stamp's or statue's figures (each kind's table), a key's opener, and the keychain's rolled flag.
HELD_ELSEWHERE = frozenset({
    "internal_name", "type", "display_name", "drop_source", "drop_source_kind", "drop_chance", "bonus",
    "item_id", "key", "second_bonus_rolled",
})


class ItemEntry(Model):
    """An item's id, its place in the Picture Book (from 1), then its kind's block's plain fields, each where it
    holds a value; an object in its block (a card's data, a stamp's curve) is a table of its own."""

    internal_name: str
    slab_order: Count | None = None
    specific: SerializeAsAny[BaseItem] = Field(exclude=True)

    class Meta:
        match_on = "internal_name"
        #: A position in a menu, which renumbers every later item when one is inserted.
        hide = ("slab_order", "internal_name")

    def derived(self) -> dict[str, object]:
        """The block's plain fields by their keys, those empty or held elsewhere left out."""
        block = self.specific
        held = {info.alias or name: field_value(block, name) for name, info in type(block).model_fields.items()
                if name not in HELD_ELSEWHERE}
        return {name: value for name, value in filled(held).items() if not isinstance(value, (Model, list, dict))}

    @property
    def description(self) -> str:
        """The description a player reads; empty for a kind the game writes none for."""
        return self.specific.description if isinstance(self.specific, DescItem) else ""
