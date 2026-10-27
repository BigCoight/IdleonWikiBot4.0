"""The event box monsters drop: its gates, its roll, the daily cap, and the tokens beside it.

One site, the kill handler (``ActorEvents_1._event_KILL`` in 1.22): a chain of
tests joined by ``&&``, the event's own among them
(``"On"==""+p._customBlock_eventStatus()``), ending in a sequence::

    gates && (1==c.randomInt(1, ONE_IN) && (DropSomething(BOX, 1, …),
                                            OLA[29] = OLA[29] + 1,
                                            50 == OLA[29] && (OLA[325] = OLA[325] + 1, …)),
              D.contains(InventoryOrder, "Quest111") || DropSomething("Quest111", 1, …),
              …)

**The tokens are beside the roll, not after it**: each is dropped on any kill
the gates pass, unless its test (the item already held, or an account slot
set) holds.

The box is a literal (``"Quest109"``) up to 1.09; from 1.09a it is the
``Event_BoxDrop`` name (``x._customBlock_RunCodeOfType("Event_BoxDrop")``),
which ``event_names`` reads. The roll's bound is kept as the code writes it
and, where it has the shape every archived build uses
(``Math.max(a, a + Math.round(b*Math.floor(L/c) + d*Math.floor(L/e)))``), as its
numbers.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.box_drop import EventBoxDrop
from idleonwikibot.models._core.base import Model


class Step(Model):
    """One of ``OneInTerms.steps``."""

    times: int
    per_levels: int


class OneInTerms(Model):
    """``EventBoxDropRecord.one_in_terms``."""

    at_least: int
    base: int
    steps: list[Step]
    #: The level the bound stops rising at (``Math.min(cap, level)``, 1.24 on), where it has one.
    level_cap: int | None = None


class Cap(Model):
    """One of ``EventBoxDropRecord.caps``."""

    slot: int
    below: int


class AtCap(Model):
    """``EventBoxDropRecord.at_cap``."""

    slot: int
    at: int
    raises: dict[str, float]


class Token(Model):
    """One of ``EventBoxDropRecord.tokens``."""

    item: str
    unless: str
    sets: dict[str, int]


class EventBoxDropRecord(Model):
    """The ``event_box_drop`` record."""

    place: str
    gates: list[str]
    one_in: str
    #: None where the bound has a shape :func:`_terms` does not read; ``one_in`` keeps its text.
    one_in_terms: OneInTerms | None = None
    caps: list[Cap]
    level_above: int | None
    item_from: str | None = None
    on_drop: dict[str, float]
    at_cap: AtCap
    tokens: list[Token]
    item: str | None = None


EVENT_BOX_DROP = Fact(
    name="event_box_drop",
    at=WHOLE_FILE,
    about="the event box monsters drop: its gates, roll, daily cap and the tokens beside it",
    read=EventBoxDrop(),
    gives=EventBoxDropRecord,
)
