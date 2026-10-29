"""What a trap yields at each of the times it can be set for."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, ShippedName


class TrapBoxTime(Model):
    """One row of a trap's ladder: how long, and what it multiplies.

    Source row, four columns::

        [3600, 2, 4, 1]

    The third column is a multiplier and the fourth says which one it is: 0 for
    experience, 1 for shiny chance. Spread across two fields with the other left
    at zero, that reads as "no shiny bonus" rather than "this row is not about
    shininess". The two-field shape is what the wiki template consumes and is
    kept, but the flag is validated rather than assumed, because a third
    kind of multiplier would otherwise silently become a row of zeroes.
    """

    time: Count = column(0)
    qty_x: Count = column(1)
    exp_x: Count
    shiny_x: Count

    def render(self) -> str:
        multiplier = f"{self.exp_x}x exp" if self.exp_x else f"{self.shiny_x}x shiny"
        return f"{self.time}s: {self.qty_x}x qty, {multiplier}"


class TrapBox(Model):
    """One trap's whole ladder."""

    times: list[TrapBoxTime]

    #: The trap item's shipped name -- `TrapBoxSet1` is `Cardboard Traps`.
    #: The repository calls these keys invented; the game ships items under
    #: exactly those names, so they are the game's after all.
    display_name: ShippedName = None

    def render(self) -> str:
        return f"{len(self.times)} settings"
