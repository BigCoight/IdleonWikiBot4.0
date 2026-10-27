"""A post office box's three bonuses with as many boxes in it as the game allows."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class PostOfficeBoxCap(Model):
    """The most boxes a shipment takes, and each bonus at that many.

    Each bonus is ``PostOfficeINFO("BonusAmount")`` run as the game writes
    it, the character's own boxes bound to :attr:`most_boxes`.
    """

    #: The box's name, as `PostOfficeBoxUpgradeRepo` keys it.
    box: str
    #: The largest whole number of boxes below the box's cap column: the game
    #: allows a spend while the total stays under it.
    most_boxes: Count
    at_most: list[Numeric]

    class Meta:
        match_on = "box"

    def render(self) -> str:
        return f"{self.box}: {self.most_boxes} boxes, {self.at_most}"
