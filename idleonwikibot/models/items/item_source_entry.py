"""One way the game gives out an item, as a table without nesting holds it."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.items.item_source import ItemSource


class ItemSourceEntry(Model):
    """One source of an item, at its place in the item's list (from 1), then the source's kind, amounts, table
    and provenance where they hold a value; its reference, name, page, condition, editions and flags are the
    page's to write."""

    item: str
    ordering: Count
    source: ItemSource = Field(exclude=True)

    def derived(self) -> dict[str, object]:
        """The source's kind, amounts, table and provenance, the empty left out."""
        one = self.source
        held: dict[str, object] = {
            "kind": one.kind, "quantity": one.quantity, "chance": one.chance, "table": one.table,
            "rolls": one.rolls, "named_by": one.named_by, "origin": one.origin,
        }
        return {name: value for name, value in held.items() if value is not None and value != ""}
