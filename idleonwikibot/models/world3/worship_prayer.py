"""Prayers."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric


class WorshipPrayer(Model):
    """One prayer: a bonus paid for with a matching curse.

    Two fields are *looked up* from column 8 rather than taken from it -- the
    zone name and the soul it is bought with -- so the repository supplies those
    two and lets the row fill in the rest. Everything that is a raw value says
    which column it is, here, once: the layout was written out twice before, as
    a row of constants in the repository and as a field list here, and two
    statements of one layout are two chances to disagree.

    Field order is the exported order and is not the column order,
    which is why the columns are worth declaring rather than inferring from the
    order they are written in.
    """

    name: DisplayText = column(0)
    id: Count = column(5)
    bonus: DisplayText = column(1)
    curse: DisplayText = column(2)
    #: The developer's notes: `Base QTY, +1/10th per lv`.
    base_quantity: Numeric = column(3)
    #: The developer's notes: `QTY per lv for Curse`.
    curse_quantity_per_level: Numeric = column(4)
    #: The soul the prayer is bought with, as an item name. Derived from the
    #: zone at column 8, not read from a column of its own.
    soul: str
    cost_mult: Count = column(6)
    #: Likewise: the zone at column 8, named.
    unlock_zone: str
    unlock_wave: Count = column(7)
    #: Column 9, which arrived in 1.50 -- older rows are nine wide and get -1,
    #: so it is filled in by the repository rather than declared as a column.
    max_level: Count

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
