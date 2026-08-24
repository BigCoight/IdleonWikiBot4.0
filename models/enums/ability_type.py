"""Which slot a pet gene's ability belongs to."""

from __future__ import annotations

from enum import IntEnum


class AbilityType(IntEnum):
    """The game stores this as a small integer rather than a name."""

    Red = 0
    Green = 1
    Special = 2
    Unsure = 3
