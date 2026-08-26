"""What a trap yields at each of the times it can be set for."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, ShippedName


class TrapBoxTime(Model):
    """One row of a trap's ladder: how long, and what it multiplies.

    Source row, four columns::

        [3600, 2, 4, 1]

    The third column is a multiplier and the fourth says which one it is: 0 for
    experience, 1 for shiny chance. 3.0 spread it across two fields and left the
    other at zero, which reads as "no shiny bonus" rather than "this row is not
    about shininess". That shape is kept -- it is what the wiki template
    consumes -- but the flag is validated rather than assumed, because a third
    kind of multiplier would otherwise silently become a row of zeroes.
    """

    time: Count
    qty_x: Count
    exp_x: Count
    shiny_x: Count

    class Meta:
        leaf = True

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
