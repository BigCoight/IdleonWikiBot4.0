"""Which equipment set an item belongs to."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, ShippedName


class ItemSet(Model):
    """An item and the set its display name puts it in.

    Not the game's own `EquipmentSets`, which is a different and smaller table of
    hand-curated sets with bonuses. This is the looser grouping the wiki shows:
    everything called `Amarok <something>` is the Amarok set. It is derived from
    display names and nothing else, so the threshold is what keeps it honest --
    four items sharing a first word is a set, two is a coincidence.
    """

    item: str
    set_name: str
    #: How many items share the set, which is what the threshold was applied to.
    members: Count
    display_name: ShippedName = None

    class Meta:
        match_on = "item"
        #: Both name the item this sits on, which the row it is written under
        #: has already said. `item` is how the row is addressed and
        #: `display_name` is the same name a second time.
        hide = ("item", "display_name")

    def render(self) -> str:
        return f"{self.item}: {self.set_name}"
