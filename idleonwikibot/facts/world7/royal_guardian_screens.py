"""What the Royal Guardian's screens hold that no section does.

Three facts, each read from the code that draws or runs a screen:

- **The Royal Statues' names and the items they take.** The statue screen
  draws the name as one
  character of a picture font, picked by the statue shown::

      e.setFont(c.getFont(734)), this._DT1 = "毒,毎,殻,…",
      e.drawString("" + this._DT1.split(",")[0|c.asNumber(this._GenINFO[187])], 176, 0)

  Each character is a picture of the name on that font's sheet; **no string in
  the bundle spells a name**. Read here: the font and the characters, in statue
  order. The statue is told apart from font 734's other picked lists by its
  index, ``this._GenINFO[187]``, which is the one the screen passes to
  ``RoyalG("StatueBon", …)``. The items are read from the ``removeitems``
  calls that spend them: a statue is restored with ``"<prefix>" + statue``,
  enchanted with one item named outright, and a normal statue's flair is
  bought with ``"<prefix>" + StatueInfo[statue][column]``, a statue's marble.
  A marble drops from monsters as ``DropSomething("<prefix>" + <expression>)``;
  the expression, of the current map, says which marble a map drops.
- **Glorification**, the Orblet Shop upgrade the shop draws and sells in a
  branch of its own (``4 == this._DRI``): the three texts the screen shows in
  place of its description, by the current map's state; the level the purchase
  sets, rather than raises; whether it sets the level before taking the price,
  which then reads the new level; and the chance a purchase glorifies the
  outpost.
- **The Command Rank's order of units**, which the Armory's info panel states
  for upgrade row 73 and nothing else names: the panel's text.

A shape not found exactly once is refused.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.royal_screens import (
    CommandRankOrder,
    OrbletGlorification,
    RoyalStatues,
)
from idleonwikibot.models._core.base import Model


class RoyalStatuesRecord(Model):
    """The ``royal_statues`` record."""

    font: int
    glyphs: list[str]
    restore_prefix: str
    enchant_item: str
    flair_prefix: str
    flair_column: int
    marble_drop: str


ROYAL_STATUES = Fact(
    name="royal_statues",
    at=WHOLE_FILE,
    about="the Royal Statues' name pictures and the items statues and flairs spend",
    read=RoyalStatues(),
    gives=RoyalStatuesRecord,
)

class Texts(Model):
    """``OrbletGlorificationRecord.texts``."""

    offer: str
    glorified: str
    no_outpost: str


class OrbletGlorificationRecord(Model):
    """The ``orblet_glorification`` record."""

    upgrade: int
    texts: Texts
    level_set: float
    set_before_paying: bool
    chance: float


ORBLET_GLORIFICATION = Fact(
    name="orblet_glorification",
    at=WHOLE_FILE,
    about="Glorification's texts, the level its purchase sets, and its chance to glorify",
    read=OrbletGlorification(),
    gives=OrbletGlorificationRecord,
)

class CommandRankOrderRecord(Model):
    """The ``command_rank_order`` record."""

    upgrade: int
    text: str


COMMAND_RANK_ORDER = Fact(
    name="command_rank_order",
    at=WHOLE_FILE,
    about="the Royal Armory panel's text naming the order of the Command Rank's units",
    read=CommandRankOrder(),
    gives=CommandRankOrderRecord,
)
