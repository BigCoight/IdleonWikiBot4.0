"""Prayers."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import at_slot
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class WorshipPrayer(BonusCurved):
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
        hide = ("id",)
        costs = (Cost(
            formula="jsround(ifless(L, 6, {cost_mult} * (1 + (4 + {place} / 25) * L), min(2000000000, ifequal({place}, 9, "
                    "{cost_mult} * (1 + (2 + {place} / 20) * L) * pow(1.3, L - 5), "
                    "{cost_mult} * (1 + (1 + {place} / 20) * L) * pow(1.12, L - 5)))))",
            paid_in="soul", levels="max_level",
        ),)

    def render(self) -> str:
        return self.name

    #: The curse at each level, grown the same way over its own base.
    curse_curve: LevelCurve | None = None

    def own_curve(self) -> LevelCurve | None:
        """``round(PrayerInfo[i][3] × max(1, 1 + (level − 1)/10))`` (``prayersReal``)."""
        return LevelCurve.per_level(self.base_quantity / 10, self.base_quantity * 0.9)

    def other_curves(self) -> dict[str, LevelCurve | None]:
        """The curves of the row's other marks, by field."""
        return {
            "curse_curve": LevelCurve.per_level(self.curse_quantity_per_level / 10, self.curse_quantity_per_level * 0.9),
        }

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A prayer's bonus (slot 0) or its curse (slot 1)."""
        return BonusFace(name=str(self.name), text=text, curve=counted(self.curse_curve if slot == 1 else self.bonus_curve))

    def term_text(self, slot: int | None) -> str:
        """The words of the prayer's bonus (slot 0) or its curse (slot 1)."""
        return at_slot([self.bonus, self.curse], slot)
