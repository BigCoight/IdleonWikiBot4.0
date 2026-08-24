"""DreamChallenge."""

from __future__ import annotations

from models.base import Model, column
from models.types import Count, DisplayText


class DreamChallenge(Model):
    """One DreamChallenge row."""

    challenge: DisplayText = column(0)
    req: Count = column(1)
    reward: DisplayText = column(2)
    filler: DisplayText = column(3)

    class Meta:
        width = 4
