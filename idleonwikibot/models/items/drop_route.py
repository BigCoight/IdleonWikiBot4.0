"""How a monster reaches an item it drops."""

from __future__ import annotations

from enum import StrEnum


class DropRoute(StrEnum):
    """Whether a monster drops an item itself or through a shared table.

    The distinction is the one thing a chance on a drop cannot say on its own. A
    direct drop's chance is the monster's own roll; a shared table's is two rolls
    multiplied, and a reader checking a number against the game will find the
    second one nowhere -- what the game holds is the two halves.
    """

    #: The monster's own drop list names the item.
    Direct = "Direct"
    #: The monster rolls onto a shared table and the table names the item, so the
    #: chance recorded is both rolls multiplied together.
    SharedTable = "SharedTable"
