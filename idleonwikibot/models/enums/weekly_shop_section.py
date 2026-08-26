"""Which half of the weekly boss shop a line belongs to."""

from __future__ import annotations

from enum import StrEnum


class WeeklyShopSection(StrEnum):
    """`WeeklySHOP`'s two groups.

    The game distinguishes them by position only. Naming them is 3.0's reading
    and it is plainly right: the first group's rows are all `UImain_*` internal
    names with `filler` for a description, and the second group's are equipment
    and quest items with real descriptions.
    """

    UI = "UI"
    Items = "Items"
