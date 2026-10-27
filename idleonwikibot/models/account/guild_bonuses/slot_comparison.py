"""How a state test compares an account slot with a number."""

from __future__ import annotations

from enum import StrEnum


class SlotComparison(StrEnum):
    """The comparison of ``slot <comparison> value``, the slot always on the left.

    The game writes the literal on either side (``400<=slot``); the reader turns
    it round, so ``400<=slot`` is :attr:`AtLeast` 400, and a test the path failed
    is the opposite comparison.
    """

    Below = "<"
    AtMost = "<="
    Above = ">"
    AtLeast = ">="
    Equal = "=="
    NotEqual = "!="
