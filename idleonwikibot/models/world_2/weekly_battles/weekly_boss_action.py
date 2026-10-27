"""Weekly boss actions."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText, Numeric
from idleonwikibot.models.world_2.weekly_battles.action_type import ActionType


class WeeklyBossAction(Model):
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

    class Meta:
        hide = ("key",)
