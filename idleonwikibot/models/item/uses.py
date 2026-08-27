"""Everywhere one item is used."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Numeric, ShippedName


class Use(Model):
    """One place an item is spent.

    ``repository`` names which table wants it and ``key`` which row of that
    table, so a consumer can look the row up rather than being handed a copy of
    it. 3.0 stored a rendered display name here as well -- `"Boxing Gloves
    Recipe"` -- which is a second copy of a name that can drift from the first.
    """

    repository: str
    key: str
    quantity: Numeric | None = None

    class Meta:
        leaf = True
        match_on = "key"

    def render(self) -> str:
        return f"{self.repository}: {self.key}"


class ItemUses(Model):
    """Every place one item is spent."""

    item: str
    display_name: ShippedName = None
    uses: list[Use] = []

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.display_name or self.item}: {len(self.uses)} uses"
