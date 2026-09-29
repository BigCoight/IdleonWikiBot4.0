"""Titans: the giant-monster spawns."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText


class CompassTitan(Model):
    """One titan.

Row, thirteen columns wide. The developer's own notes name nine of them.

    **Columns 5 to 8 stay unnamed, and the author is why.** Their note against
    those four reads *"none of these were used, they were gonna be for elemental
    resistence"*, and then *"huh i guess i went with something else, i thought
    they had elemental resistence"*. That is the author not remembering, which
    is not the same as the author answering -- and the measurement here agrees
    with the first half and settles nothing: all four are `1` on all 35 rows.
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
    x5: Count = column(5)
    x6: Count = column(6)
    x7: Count = column(7)
    x8: Count = column(8)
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

    def render(self) -> str:
        return self.monster
