"""One trapping critter."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, Fraction, Numeric, ShippedName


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
    #: The spot on the map a trap is set: the player must stand on `map_index` at this
    #: node.
    map_node: Numeric = at(1)
    internal_name: str = at(2)
    #: Unread: nothing in the game reads column 3, which varies between 7 and 10.
    unread_column_3: Numeric = at(3, asked=True)
    #: Trapping efficiency needed for the bonus.
    efficiency_for_bonus: Count = at(4)
    base_exp: Count = at(5)
    #: A fraction, not the percentage point the game writes. `0.05`, not `5`:
    #: the column is only ever used in arithmetic, and a consumer multiplying by
    #: the game's own number is a hundred times out with nothing to say so.
    base_shiny_rate: Fraction | None = at(6, late=True, default=None)

    #: The critter's shipped name -- `Critter1` is `Fly`.
    display_name: ShippedName = None

    class Meta:
        match_on = "internal_name"
        hide = ("internal_name", "map_index")

    @property
    def shiny_name(self) -> str:
        """The internal name of this critter's shiny variant."""
        return f"{self.internal_name}A"

    def render(self) -> str:
        return str(self.internal_name)
