"""Orion and Poppy upgrades."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import DisplayText, MaybeNumeric, Numeric


class OwlUpgrade(Model):
    """One upgrade from the Owlz table.

    Orion's are rows 0-8 and Poppy's the rest, but the row shape is identical, so
    one model serves both. The name column packs two parts with a ``|``.
    """

    name: DisplayText
    x0: Numeric
    x1: Numeric
    unlock: MaybeNumeric
    description: DisplayText
    x2: Numeric

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
