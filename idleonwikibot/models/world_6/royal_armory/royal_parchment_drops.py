"""RoyalParchmentDrops."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class RoyalParchmentDrops(Model):
    """What a kill of the Parchment monster drops, by the killer's class.

    A character of class ``royal_class`` drops ``item`` at ``chance`` (before
    the Royal Armory's bonuses), ``1 + floor(bonus / 100)`` of it, the bonus being
    Royal Armory upgrade ``double_row``. Any other class drops
    ``other_quantity`` of ``other_item`` on every kill.
    """

    #: The monster's id.
    monster: str
    #: The class id that rolls for ``item``.
    royal_class: int
    item: str
    chance: Numeric
    #: The Royal Armory upgrade whose bonus is the chance of one more.
    double_row: int
    other_item: str
    other_quantity: int

    class Meta:
        hide = ("double_row",)
