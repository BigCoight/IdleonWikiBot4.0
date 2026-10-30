"""One villager building in the Hole."""

from __future__ import annotations

from typing import Annotated

from pydantic import BeforeValidator, Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText, Numeric

#: What column 4 holds on a building whose price is its flat cost.
FLAT = "1"


def _flat(value: object) -> object:
    """Column 4: ``"1"`` where the flat cost applies, the game's blank ``f`` not.

    Anything else is passed through for pydantic to refuse: a third value is a
    rule this model does not know.
    """
    if value == FLAT:
        return True
    if value == "f":
        return False
    return value


class HoleBuilding(Model):
    """A schematic of Kaipu's: what it costs, and what it does.

    Named by the game's own rules. ``BuildCost`` charges column 3 as it stands
    where column 4 is ``"1"``, and otherwise a curve of the schematic's
    position chosen by column 2 (below 10, below 20, or above). Column 2 is
    also the slot of the Hole's resources (`Holes[9]`) the price is paid from,
    and the screen draws the schematic in square frame ``min(4, column 1)``
    (``HoleUIbuildSq<n>``).

    Where Kaipu's screen lists the building is :class:`SchematicSlot`'s.
    """

    name: DisplayText = at(0)
    #: Picks the square frame the screen draws: ``HoleUIbuildSq<min(4, frame)>``.
    frame: Count = at(1)
    #: The slot of `Holes[9]` the price is paid from.
    cost_resource: Count = at(2)
    #: The price where :attr:`flat_cost_applies`; unread otherwise.
    flat_cost: Numeric = at(3)
    #: The game writes ``"1"`` here on 26 of the 107 rows and its blank ``f`` on
    #: the rest, whose price is the curve.
    flat_cost_applies: Annotated[bool, BeforeValidator(_flat)] = at(4)
    description: DisplayText = at(5)

    class Meta:
        width = 6
        match_on = "name"

    def render(self) -> str:
        return str(self.name)


class SchematicSlot(Model):
    """A place in Kaipu's list (the ``t`` ``BuildCost`` takes) and the ``HolesBuildings`` row it names: the
    entry the game's logic annotates ``BuildCost`` lists rows by place, not places by row."""

    position: Count
    #: The ``HolesBuildings`` row offered at this place: how the slot finds its building, not a value of its own.
    building: Count = Field(exclude=True)

    class Meta:
        hide = ("position",)
        match_on = "position"

    def render(self) -> str:
        return f"{self.position}: building {self.building}"


class Schematic(SchematicSlot):
    """A schematic Kaipu offers: its place, the building there, and its price (``BuildCost``)."""

    name: DisplayText | None = None
    frame: Count | None = None
    cost_resource: Count | None = None
    flat_cost: Numeric | None = None
    flat_cost_applies: Annotated[bool, BeforeValidator(_flat)] | None = None
    description: DisplayText | None = None
    cost: float | None = None
