"""Weekly boss actions."""

from __future__ import annotations

from models.base import Model
from models.enums.action_type import ActionType
from models.types import DisplayText, Numeric


class WeeklyAction(Model):
    """One action a weekly boss can take.

    The first column packs the kind and the description together as
    ``(ATTACK) Swings wildly``, so it is split rather than read directly.
    """

    action_type: ActionType
    description: DisplayText
    scaling: Numeric
    max: Numeric
    key: str

    def render(self) -> str:
        return f"{self.action_type.value}: {self.description}"
