"""The drops a star sign's bonus rolls for: Time Candy on an AFK claim, an item on a kill.

A sign adds to a key (``DNSM.StarSigns.h.TimeCandy``, the ``star_sign_keys``
fact). Two kinds of code read such a key as a chance:

- **Candy**: ``H <= e._AwayTime / 3600 && randomFloatBetween(0, 100) < StarSigns.h.KEY
  && (..., DummyNumber = randomFloatBetween(0, 100), N1 > DummyNumber ? DummyText = "Timecandy4"
  : N2 > DummyNumber ? ... : DummyText = "Timecandy1")``: a claim of at least
  ``H`` hours rolls the key's percent, then a second roll picks the candy, each
  below its threshold, the last for the rest.
- **Item**: ``1 <= StarSigns.h.KEY && N == randomInt(lo, hi) && DropSomething("ITEM", ...)``:
  a kill drops the item one time in ``hi - lo + 1``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.world_1.star_signs.signs_reader import SignDrops
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class StarSignDropsRecord(Model):
    """The ``star_sign_drops`` record."""

    #: Each candy roll: its key, the claim's hours, each candy and the roll it is below.
    candy: list[dict[str, Json]]
    #: Each item drop: its key, the item, one time in how many kills.
    items: list[dict[str, Json]]


#: The drops a star sign's bonus rolls for.
STAR_SIGN_DROPS = Fact(
    name="star_sign_drops",
    at=WHOLE_FILE,
    about="the drops a star sign's bonus rolls for: Time Candy on an AFK claim, an item on a kill",
    read=SignDrops(keys=Name("StarSigns"), read="DNSM.h.StarSigns.h."),
    gives=StarSignDropsRecord,
    place=Place("Star Signs"),
)
