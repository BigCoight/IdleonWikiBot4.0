"""Stamps."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models.base import Model
from idleonwikibot.models.common.component import Component, component_for
from idleonwikibot.models.common.scaling import Scaling
from idleonwikibot.models.item.definition import ItemDefinition
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.bonus_item import BonusItem
from idleonwikibot.models.item.specific.tables import stamp_books
from idleonwikibot.models.types import Count, Numeric, despace

#: How many comma-separated values a stamp's data line holds.
STAMP_COLUMNS = 13


class StampData(Model):
    """The upgrade curve behind one stamp.

    Packed into the stamp's first description line as thirteen comma-separated
    values. Five of them are named -- the rest are curve coefficients nothing in
    the bundle reads by a name, so they keep their positions rather than being
    given invented meanings.
    """

    effect: str
    #: How the bonus grows with the stamp's level: the game's own function and
    #: the two arguments it takes. `{{stampdata}}` publishes them as `ftype=`,
    #: `x1=` and `x2=` -- together, and naming neither coefficient -- which is
    #: the same answer `{{Bubble}}` gives for a bubble's.
    scaling: Scaling | None = None
    upgrade_interval: Numeric
    material: Component
    start_value: Numeric
    material_cost_exponent: Numeric
    starting_cost: Numeric
    coin_cost_exponent: Numeric
    i10: Numeric
    upgrade_text: str
    i12: Numeric

    def render(self) -> str:
        return f"{self.effect} ({self.scaling.func if self.scaling else ''})"


class StampItem(BonusItem):
    """A stamp, which is a book, a number in that book, and a curve.

    Its ``Type`` is not the game's -- every stamp says ``Stamp`` -- but which of
    the three books it is in, worked out from its id: a three-digit id leads
    with the book, a shorter one is in the first. The last two digits are its
    number within the book, which is also how its bonus text is found.
    """

    #: The stamp's number within its book, from 1.
    item_id: Count
    stamp_data: StampData

    @classmethod
    def from_definition(
        cls, definition: ItemDefinition, bonus: str = ""
    ) -> Self:
        """Build a stamp.

        Args:
            definition: The item's entry.
            bonus: The bonus line for this stamp, which the repository reads
                out of `StampDescriptionRepo`.
        """
        book, number = cls.place_of(definition)
        base = BaseItem.from_definition(definition)
        return cls(
            **{**base.model_dump(), "type": book},
            description="",
            bonus=bonus,
            item_id=number,
            stamp_data=cls.data_of(definition),
        )

    @classmethod
    def place_of(cls, definition: ItemDefinition) -> tuple[str, int]:
        """Which book this stamp is in, and its number within it.

        Raises:
            IndexError: If the id names a book that does not exist.
        """
        identifier = str(definition.detail.item_id)
        book = int(identifier[0]) if len(identifier) > 2 else 0
        return stamp_books()[book], int(identifier[-2:]) + 1

    @classmethod
    def data_of(cls, definition: ItemDefinition) -> StampData:
        """Unpack the curve from the stamp's first description line.

        Raises:
            ValueError: If the line does not hold thirteen values, naming the
                stamp. Indexing straight into the split raises on the twelfth
                entry and names nothing.
        """
        block = definition.require_described()
        values = block.desc_line1.split(",")
        if len(values) != STAMP_COLUMNS:
            raise ValueError(
                f"Stamp {definition.detail.internal_name!r} has "
                f"{len(values)} data value(s), expected {STAMP_COLUMNS}"
            )
        # The numbers arrive as the strings the game wrote them as -- one of
        # them as "\t1", which an integer type reads as a failure and records
        # as -1 -- so validation coerces them rather than the caller.
        return StampData.model_validate(
            {
                "effect": values[0],
                "scaling": {
                    "func": values[1],
                    "x1": values[2],
                    "x2": values[3],
                },
                "upgrade_interval": values[4],
                # The material is named without a quantity: how many are needed
                # is the curve's job, not the row's.
                "material": component_for(values[5], -1),
                "start_value": values[6],
                "material_cost_exponent": values[7],
                "starting_cost": values[8],
                "coin_cost_exponent": values[9],
                "i10": values[10],
                "upgrade_text": despace(values[11]),
                "i12": values[12],
            }
        )
