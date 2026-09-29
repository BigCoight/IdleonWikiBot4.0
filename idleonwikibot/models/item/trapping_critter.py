"""One trapping critter."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, Fraction, Numeric, ShippedName


class TrappingCritter(Model):
    """A critter, its experience, and how often it comes up shiny.

    ``map_index`` is the position of the critter's map in the game's map list.
    The index is kept and the lookup is left to whoever has `MapNameRepo` in
    hand, so this repository does not have to build another one to describe seven
    values.

    The shiny variant's internal name is the critter's with `A` on the end --
    the game's own convention, checked against the item tables rather than
    assumed.
    """

    map_index: Count = at(0)
    x1: Numeric = at(1)
    internal_name: str = at(2)
    x2: Numeric = at(3)
    #: Trapping efficiency needed for the bonus.
    efficiency_for_bonus: Count = at(4)
    base_exp: Count = at(5)
    #: A fraction, not the percentage point the game writes. `0.05`, not `5`:
    #: the column is only ever used in arithmetic, and a consumer multiplying by
    #: the game's own number is a hundred times out with nothing to say so.
    base_shiny_rate: Fraction = at(6)

    #: The critter's shipped name -- `Critter1` is `Fly`.
    display_name: ShippedName = None

    class Meta:
        width = 7
        match_on = "internal_name"

    @property
    def shiny_name(self) -> str:
        """The internal name of this critter's shiny variant."""
        return f"{self.internal_name}A"

    def render(self) -> str:
        return str(self.internal_name)
