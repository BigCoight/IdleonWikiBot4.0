"""One alchemy vial."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class AlchemyVial(Model):
    """A vial: what it is brewed from, how often that works, and what it gives.

    The game keeps a vial's text with the bubbles, in the fifth group of
    `AlchemyDescription`, and everything else about it in three tables of its
    own that nothing read until now. `AlchemyBubbleRepo` has the text; this has the
    ingredient, the chance and the thresholds.

    No shipped name: the key is the vial's own name and `item` is the id, so
    asking the item namespace about the key would be the category error
    `repos/_core/names.py` prevents. `ItemDetailRepo` names the ingredient.

    ``quantity_required`` is shared by every vial: the *n*th entry is how many
    of the vial's own item the upgrade from level *n* to *n + 1* takes. One list
    on every row would be 86 copies of the same fourteen numbers, so it is not
    carried here -- `AlchemyVialRepo.thresholds` holds the one copy, and
    `AlchemyVialLevelRepo` the same as rows.
    """

    index: Count
    name: DisplayText
    #: The item the vial is brewed from.
    item: str
    #: Per cent chance of the brew working, as the game writes it.
    chance: Numeric

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.name}: {self.item} at {self.chance}%"
