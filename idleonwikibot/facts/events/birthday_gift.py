"""What the Journeyman's It's Your Birthday! talent drops, from its ``"Gift"`` animation.

450 ms after the cast the handler draws a number from 0 to 100 and drops the
item of the first band the draw is under, then draws again and drops it twice
below ``double_below``::

    t = randomFloatBetween(0, 100)
    4 > t ? "ResetFrag" : 10 > t ? "Timecandy1" : ... : 46 > t ? "ExpBalloon2" : "PremiumGem"
    t = randomFloatBetween(0, 100)
    20 > t ? 2 : 1

Both are threshold chains in the function that tests ``"Gift"``: the bands are
the one giving ``"ResetFrag"``, the count the test beside them that sets ``DummyNumber`` to 2 or 1.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.chain import Chain
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The animation the talent plays, whose handler holds both chains.
GIFT = Literal("Gift")


class GiftBand(Model):
    """One band of the draw: the item dropped below ``below`` (None for the last)."""

    below: float | None
    item: str


class BirthdayGiftRecord(Model):
    """The ``birthday_gift`` record."""

    bands: list[GiftBand]
    #: A second draw below this drops the item ``double_times`` times.
    double_below: float
    double_times: int
    #: The talent that casts it.
    talent: int


BIRTHDAY_GIFT = Fact(
    name="birthday_gift",
    at=WHOLE_FILE,
    about="what the It's Your Birthday! talent drops, by band of its draw, and how often twice",
    read=Join(
        {
            "bands": Chain(anchor=GIFT, holds="ResetFrag", into="bands", value="item"),
            # The second draw, beside the bands: its threshold and the count below it.
            "double": Pieces(
                anchor=GIFT,
                pieces=(
                    "$double_below > DummyNumber ? DummyNumber = $double_times : DummyNumber = 1",
                    # The talent whose cooldown the same callback may reset: the gift's own.
                    "GetTalentNumber(1, $talent) > random.randomFloatBetween($_, 100)",
                ),
                holes={"double_below": Number(), "double_times": Int(), "talent": Int()},
            ),
        },
        flat=True,
    ),
    gives=BirthdayGiftRecord,
    place=Place("Events"),
)
