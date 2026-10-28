"""What each event box can hold, read from the code that opens it.

An event box is an item whose use runs code, not a table. The inventory's
handler (``scripts.ActorEvents_38``) names the box, sets a trigger and calls one
of three open functions::

    if ("Quest85" == "" + h.string(InventoryOrder[slot]))
        this._TRIGGERtext = "3rdYearAnni", this._customEvent_OpenEventBox2();

and the open function rolls the box's contents in its branch for that trigger.

**A box is read from the statements that test its own trigger**, in the order
the function holds them: the branch that rolls it, and any later statement
that overrides its outcome (``"OpenGiftmasGold24"==this._TRIGGERtext&&
(DummyText2="Timecandy9")``). The roll reader (:mod:`core.extract.rolls`) runs
them with the trigger known, so the tests settle. Reading the whole function
instead reads rolls no trigger gates -- a looped card roll shared by several
branches -- into every box.

A box whose contents are a monster rather than an item names it in another
attribute and is not read here; a box whose function holds no outcome for its
trigger is recorded with none, rather than left out.

**A box's counter** is the account slot its statements raise by one each time
one is opened -- ``OptionsListAccount[25]``, which the box's own dialogue calls
"boxes opened". A test of that slot in an outcome's path reads the count *after*
the raise when the raise comes before the roll, so ``400<=slot`` is the 400th
box. ``counter`` records the slot and whether it is raised before the roll; a
box whose statements raise no slot by one, or more than one, has none.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.roll_leaf import RollLeaf
from idleonwikibot.facts.events.boxes_reader import OpenedBoxes
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The inventory's behaviour, which opens the boxes.
INVENTORY = "scripts.ActorEvents_38"

#: What an open function's branches test to select a box.
TRIGGER = "this._TRIGGERtext"


class Counter(Model):
    """``EventBoxesBox.counter``."""

    slot: int
    before_roll: bool


class RarePrize(Model):
    """A box's rare prize: one in ``one_in`` opens, its odds stepping with each open."""

    item: str
    every: int
    below: int
    one_in: int
    hits: int
    base: float
    step: float
    floor: float
    adds: int


class SpawnedStat(Model):
    """A spawned monster's stat: ``(stat + add) * mul ** power``, as the box's code scales it."""

    add: float
    mul: float
    power: float


class BoxRules(Model):
    """What a box's code decides beyond its rolls: its rare prize, and how the
    monsters it spawns are scaled, by stat (``hp``, ``exp``)."""

    rare: RarePrize | None
    spawned: dict[str, SpawnedStat]


class EventBoxesBox(Model):
    """One of ``EventBoxesRecord.boxes``."""

    box: str
    trigger: str
    opens_with: str
    counter: Counter | None = None
    outcomes: list[RollLeaf]
    rules: BoxRules | None = None


class EventBoxesRecord(Model):
    """The ``event_boxes`` record."""

    boxes: list[EventBoxesBox]


EVENT_BOXES = Fact(
    name="event_boxes",
    at=WHOLE_FILE,
    about="what each event box rolls when opened, with the chance of each outcome",
    read=OpenedBoxes(Screen(named=INVENTORY), trigger=TRIGGER, opens="_customEvent_OpenEventBox"),
    gives=EventBoxesRecord,
    place=Place("Events"),
)
