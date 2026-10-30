"""One possible reward from an arcade ball."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText
from idleonwikibot.models._core.units import PercentFigure


class ArcadeReward(Model):
    """What one arcade tier can pay out, and how often.

    Named by what the game does with each column rather than by their shape::

        addImgInst( replace(ArcadeRewardPossibilities[t][n][0], "a", "") + ".png" )
        drawString( "(" + ...[t][n][1] + ")_" )
        drawString( ...[t][n][2] + "%" )

    ``amount`` is a string, not a number: most rows hold one, and
    ``50xLV`` is what the game writes where the payout scales with a level.
    """

    #: Which tier of the arcade this reward belongs to.
    tier: Count
    #: The reward's own id, as the game writes it -- ``a7``. Stripping the
    #: leading letter gives the stem of its picture.
    id: DisplayText = column(0)
    #: How much one payout gives. A number on most rows and a phrase on a few.
    amount: str = column(1)
    #: Percentage chance of this reward, out of the tier's own total.
    chance: PercentFigure = column(2)

    class Meta:
        width = 3
        match_on = "id"
        hide = ("id",)

    def render(self) -> str:
        return f"{self.tier}: {self.id} x{self.amount} ({self.chance}%)"


def picture_number(reward: str) -> int:
    """The number of a reward's picture on the wiki: its id's stem, counted from 1 (``a7`` is 8)."""
    return int(reward[1:]) + 1
