"""The class level at which a family bonus reaches a whole point."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class FamilyBonusBreakpoint(Model):
    """The least level of a class whose family bonus is at least ``points``.

    Where the game floors the bonus -- the Elemental Sorcerer's, which it adds
    to every talent above level 1 as ``Math.floor(FamBonusQTYs[68])`` -- these
    are the levels at which the bonus goes up.
    """

    #: The class's index, as `GameClassRepo` keys it.
    class_index: Count
    points: Count
    level_required: Count

    def render(self) -> str:
        return f"class {self.class_index}: {self.points} at {self.level_required}"

    class Meta:
        hide = ("class_index",)
