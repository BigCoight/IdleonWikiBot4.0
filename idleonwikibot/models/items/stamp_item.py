"""Stamps."""

from __future__ import annotations

from typing import ClassVar, Self

from idleonwikibot.models._core.common.component import Component, component_for
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import Count, Numeric, despace
from idleonwikibot.models.items.base_item import BaseItem
from idleonwikibot.models.items.bonus_item import BonusItem
from idleonwikibot.models.items.tables import stamp_books

#: How many comma-separated values a stamp's data line holds.
STAMP_COLUMNS = 13


class StampData(BonusCurved):
    """The upgrade curve and the two cost curves behind one stamp.

    Packed into the stamp's first description line as thirteen comma-separated
    values, and every one of them is named, because the game reads every one of
    them: ``_customBlock_StampDetails`` splits the line and
    ``_customBlock_StampCostss`` builds both costs out of it in a single
    expression each.

        material cost = [6] * discounts * pow([7], (round(level / [4]) - 1) ** 0.8)
        coin cost     = [8] * bribe     * pow(max(1.05, [9] - ...), level * (10 / [4]))

    **In both, the column is the base of the power and not its exponent.** The
    exponent is worked out from the stamp's level; a name saying ``exponent``
    puts this project's arithmetic on the game's column and reads exactly like a
    measured one, which is how ``material_cost_exponent`` stood for as long as
    it did.

    The wiki publishes these as ``i4`` and ``i6``-``i12`` -- the game's column
    numbers -- and goes on doing so whatever they are called here: the
    ``{{stampdata}}`` call names its parameters after the columns and not after
    these fields.
    """

    #: What the bonus is, and the key the game looks it up by:
    #: `_customBlock_StampBonusOfTypeX` is called with this column and nothing
    #: else, so it is a bonus type and not a sentence for a reader.
    effect: str
    #: How the bonus grows with the stamp's level: the game's own function and
    #: the two arguments it takes. `{{stampdata}}` publishes them as `ftype=`,
    #: `x1=` and `x2=` -- together, and naming neither coefficient -- which is
    #: the same answer `{{Bubble}}` gives for a bubble's.
    scaling: Scaling | None = None
    #: Levels per cost step. The game divides the stamp's level by it in both
    #: cost branches, again in `_customBlock_StampOverLevel` as `200 / (20 * i4)`,
    #: and again to pick the font the level is drawn in.
    upgrade_interval: Numeric
    #: What an upgrade is paid in. Pushed into the cost list as the first of the
    #: two entries the game builds, the second being the quantity below.
    material: Component
    #: What the material cost is multiplied out from: the quantity at level 0,
    #: before the power and before the alchemy and sigil discounts.
    material_cost_base: Numeric
    #: The base of the power the material cost grows by, raised to
    #: `(round(level / upgrade_interval) - 1) ** 0.8`. **Not the exponent.**
    material_cost_growth: Numeric
    #: What the coin cost is multiplied out from: the price at level 0, before
    #: the power and before the bribe discount.
    coin_cost_base: Numeric
    #: The base of the power the coin cost grows by -- itself shaded down a
    #: little as the level rises, and floored at 1.05. **Not the exponent.**
    coin_cost_growth: Numeric
    #: Which entry of `save.Lv0` lets this stamp go past its maximum level:
    #: `_customBlock_StampOverLevel` reads `Lv0[i10]` and refuses to run at all
    #: unless this is above zero. **Zero is not skill zero** -- it is 94 of the
    #: 128 stamps, and the UI writes `Main` against it rather than a number.
    overlevel_skill: Numeric
    #: What the next level gives, drawn in the stamp window as it stands. The
    #: one column of the thirteen that is text for a person rather than a number
    #: for the game.
    upgrade_text: str
    #: Pixels to shift the "owned / needed" material line right by, from 405.
    #: A layout nudge and not data: 97 of the 128 stamps leave it at 0, and the
    #: game reads it in one `drawString` and nowhere else.
    material_text_offset: Numeric

    def render(self) -> str:
        return f"{self.effect} ({self.scaling.func if self.scaling else ''})"

    #: The stamp's scaling.
    scaled_by: ClassVar[str] = "scaling"

    class Meta:
        #: ``StampCostss`` with no discount. Coins buy a level; at each ``upgrade_interval`` levels the
        #: material raises the most, floored below two billion.
        costs = (
            Cost(
                formula="{coin_cost_base} * pow(max(1.05, {coin_cost_growth} - L / (L + 5 * {upgrade_interval}) * 0.25), "
                        "L * (10 / {upgrade_interval}))",
                currency="Coins",
            ),
            Cost(
                formula="floor({material_cost_base} * pow({material_cost_growth}, "
                        "pow(jsround(L / {upgrade_interval}) - 1, 0.8)))",
                paid_in="material", label="Cost to raise the max level",
            ),
        )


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
                "material_cost_base": values[6],
                "material_cost_growth": values[7],
                "coin_cost_base": values[8],
                "coin_cost_growth": values[9],
                "overlevel_skill": values[10],
                "upgrade_text": despace(values[11]),
                "material_text_offset": values[12],
            }
        )

    class Meta(BaseItem.Meta):
        hide = ("item_id",)
