"""WeeklyTask."""

from __future__ import annotations

from models.base import Model, column
from models.types import DisplayText, Numeric


class WeeklyTask(Model):
    """One WeeklyTask row."""

    desc: DisplayText = column(0)
    req_for50: Numeric = column(1)
    requirement: DisplayText = column(2)
    icon: DisplayText = column(3)

    class Meta:
        width = 4
