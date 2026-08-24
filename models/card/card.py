"""Monster cards."""

from __future__ import annotations

from models.base import Model, column
from models.types import DisplayText, Numeric


class Card(Model):
    """One card.

    Source row, five columns::

        mushG  A0  5  +{_Base_HP  12

    The first two are settled by the game's own code: column 0 is the monster the
    card comes from, and column 1 is the card's id, which is what its artwork is
    named after -- ``addImgInst("2Cards" + CardStuff[g][c][1] + ".png")``.

    Columns 2 and 4 are numbers nothing in the bundle reads by a name, so they are
    left as ``x1`` and ``x2`` rather than guessed at. If you know what they are,
    rename them here.
    """

    monster: str = column(0)
    id: str = column(1)
    x1: Numeric = column(2)
    effect: DisplayText = column(3)
    x2: Numeric = column(4)

    #: The monster's name as a player sees it. A card is known by the thing it
    #: is a card *of*, so this is what the card should be called.
    display_name: str = ""

    class Meta:
        width = 5
        match_on = "id"

    def render(self) -> str:
        return self.display_name or self.id
