"""Titans: the giant-monster spawns."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class CompassTitan(Model):
    """One titan.

Row, thirteen columns wide. The developer's own notes name nine of them.

    **Columns 5 to 8 are named for what they were meant to be.** The author's
    note against those four reads *"none of these were used, they were gonna be
    for elemental resistence"*. The game agrees that they are unused: nothing
    reads them, and all four are `1` on all 35 rows. Which element each was
    for is not said, so they are numbered in row order.
    """

    monster: DisplayText = column(0)
    #: The developer's notes: `Total HP`.
    total_hp: Count = column(1)
    #: The developer's notes: `Map`.
    map_id: Count = column(2)
    #: The developer's notes: `Node`.
    node: Count = column(3)
    #: The developer's notes: `Xpos`.
    x_position: Count = column(4)
    #: Unused: nothing in the game reads column 5, which is `1` on all 35 rows.
    unused_resistance_1: Count = column(5, asked=True)
    #: Unused: nothing in the game reads column 6, which is `1` on all 35 rows.
    unused_resistance_2: Count = column(6, asked=True)
    #: Unused: nothing in the game reads column 7, which is `1` on all 35 rows.
    unused_resistance_3: Count = column(7, asked=True)
    #: Unused: nothing in the game reads column 8, which is `1` on all 35 rows.
    unused_resistance_4: Count = column(8, asked=True)
    #: The developer's notes: `Attack type`. `0` on all 35 rows.
    attack_type: Count = column(9)
    #: The developer's notes: `Attack DMG`.
    attack_damage: Count = column(10)
    #: The developer's notes: `Xface`.
    face_x: Count = column(11)
    #: The developer's notes: `Yface`.
    face_y: Count = column(12)

    class Meta:
        width = 13
        match_on = "monster"
        hide = ("map_id", "x_position")

    def render(self) -> str:
        return self.monster
