"""Everywhere one item is used."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric, QuestKey, ShippedName
from idleonwikibot.models.items.use_kind import UseKind


class ItemUsage(Model):
    """One place an item is spent.

    ``kind`` says what sort of asking it is, from a vocabulary of its own rather
    than `SourceKind` read backwards -- `Recipe` as a source is what the anvil
    makes and as a use is what the anvil eats, and one word for both would make
    those the same claim. ``repository`` names which table wants it and ``key``
    which row of that table, so a consumer can look the row up rather than being
    handed a copy of it. **No rendered display name is stored here** -- `"Boxing Gloves Recipe"`
    would be a second copy of a name that can drift from the first.
    """

    kind: UseKind
    #: Which table wants it, so a wrong use is traced back to the route that
    #: produced it. ``kind`` says what sort of asking it is; this says where to
    #: go and look.
    repository: str
    key: str
    quantity: Numeric | None = None

    class Meta:
        match_on = "key"
        #: Which repository and row this use was read out of. Provenance, kept so a
        #: wrong use is traced to what wrote it; `kind` and `quantity` say what a
        #: reader wants, which is what the item is *for*.
        hide = ("repository", "key")

    def render(self) -> str:
        return f"{self.kind}: {self.key}"


class ItemUses(Model):
    """Every place one item is spent."""

    item: str
    display_name: ShippedName = None
    uses: list[ItemUsage] = []

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.display_name or self.item}: {len(self.uses)} uses"


class ItemUseEntry(Model):
    """One use of an item, at its place in the item's list (from 1): a row of the uses every item has,
    the use's fields after the item's (``key`` a quest's `QuestKey`)."""

    item: str
    ordering: Count
    use: ItemUsage = Field(exclude=True)

    def derived(self) -> dict[str, object]:
        """The use's kind, key, repository and quantity, a quest's key a `QuestKey`; no quantity where it has none."""
        use = self.use
        key = QuestKey(use.key) if use.kind == UseKind.Quest else use.key
        held: dict[str, object] = {"kind": use.kind, "key": key, "repository": use.repository}
        return held | ({"quantity": use.quantity} if use.quantity is not None else {})
