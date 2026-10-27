"""One worship totem."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, Numeric


class WorshipTotem(Model):
    """A totem: the monster it summons, and the numbers around it.

    Column 2 is the monster -- its values are registration keys the monster
    table holds -- and the map comes from `WorshipMapType`, which says which map
    each totem is on. The other columns are named from the code that runs a
    trial: what starting one costs and requires, and how its monster and
    portal are made.
    """

    index: Count
    #: The map this totem stands on, from `WorshipMapType`.
    map_index: Count = 0
    #: The game's name for the totem, "" where it gives none (`WorshipTotemRepo`).
    name: str = ""

    #: The trial monster's HP is this times the wave's base HP.
    monster_hp_multiplier: Numeric = at(0)
    #: The trial monster is drawn through `createHueFilter(k - hue)`.
    monster_hue: Numeric = at(1)
    monster: str = at(2)
    #: The animation frame the totem is drawn with.
    totem_frame: Numeric = at(3)
    #: Where the trial's exit portal is created, across.
    portal_x: Numeric = at(4)
    #: Where the trial's exit portal is created, down.
    portal_y: Numeric = at(5)
    #: Worship charge a trial needs to start, and spends.
    charge_cost: Numeric = at(6)
    #: Worship efficiency below this gives no efficiency bonus; above it the bonus is
    #: `floor(100 * (efficiency / (10 * this)) ** 0.25)`.
    efficiency_requirement: Numeric = at(7)
    #: The Worship level a character needs: the totem says *Return when any character
    #: has Lv. {this}*.
    level_requirement: Numeric = at(8)

    class Meta:
        width = 9
        match_on = "index"
        hide = ("index", "map_index")

    def render(self) -> str:
        return f"Totem {self.index}: {self.monster}"
