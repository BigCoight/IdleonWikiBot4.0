"""Which experience track a level requirement or reward is in."""

from __future__ import annotations

from enum import IntEnum


class ExpType(IntEnum):
    """The game's skill index, used for both level gates and experience rewards.

    An `IntEnum` because the game writes numbers. **The names are hand-written
    and only four are confirmed** -- against the game's own dialogue text on
    1.20a, where `LevelType` 0 reads "Return at Class Lv. 45", 1 "Return at
    Mining Lv.20", 3 "Return at Choppin Lv. 10" and 4 "Return at Fishing
    Lv. 35". No line on 1.20a exercises the other six.
    """

    Class = 0
    Mining = 1
    Smithing = 2
    Choppin = 3
    Fishing = 4
    Alchemy = 5
    Catching = 6
    Trapping = 7
    Construction = 8
    Worship = 9
