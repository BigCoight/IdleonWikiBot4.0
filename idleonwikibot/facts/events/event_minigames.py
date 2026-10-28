"""The event screen: its minigame, the minigame's prizes and odds, and the shop lineup.

All of it is in one behaviour, ``scripts.ActorEvents_670``. Its ``init`` builds
the actor's ``_GenINFO`` by ``push`` from an empty list, so an entry's index is
its push's position, and three of them are the event's:

- ``[38]``, the shop's lineup (``"10 7 53 30 …".split(" ")``), the
  ``NinjaInfo[39]`` upgrades on sale, four to a page;
- ``[213]``, the minigame on offer (0 to 4);
- ``[242]``, the odds the screen shows for the minigame's prizes
  (``"1.318%,2.561%,…"``). A build without it wrote the odds as a draw-time
  literal (``this._DT1="1.108%,…"``) instead; that form is read where the push
  is absent.

**The wheel** draws no odds string before the selector existed: it lands by a
chain of angle tests, read as its slices (``wheel``).

**An index is proved by use**: each is read back, by the same index, in the same
behaviour. An entry this cannot prove is refused.

**A prize chain** is a chain of tests on the minigame's score -- conditionals,
or an ``if``/``else`` chain, or the one running into the other -- each arm naming
its row on the prize card (``this._DN4 = n``, absent on the wheel, whose arms
test the slot it landed on) and paying out: account slots
raised (``OptionsListAccount[310] += 10``), items given, a cooking ribbon. A
ribbon is given in one of two forms: the action
(``_customBlock_ActionBlock("GiveCookRibbon","none",16,0)``), or, in 1.04, the
ribbon's number set into ``DummyNumber2`` by an arm whose loop places it on the
``Ribbon`` shelf. Each
chain is tied to the minigame it pays for by the code: the selector test
around it (``1 == this._GenINFO[213]``), or, where it is reached by a trigger
letter (``"l" == this._TRIGGEREDtext``), the selector tests around the code that
sets that letter.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.events.minigames_reader import EventScreens
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Tier(Model):
    """One of ``Chain.tiers``."""

    test: str | None
    row: int | None
    slots: dict[str, float]
    items: list[list[int | float | str]]
    ribbons: list[int]
    computed: list[str]


class Chain(Model):
    """One of ``EventScreenRecord.chains``."""

    method: str
    #: None in a build whose screen offers the wheel alone.
    selector: int | None
    trigger: str | None
    tiers: list[Tier]


class Wheel(Model):
    """``EventScreenRecord.wheel``."""

    slot: int
    slices: list[list[int | float]]


class EventScreenRecord(Model):
    """The ``event_screen`` record."""

    lineup: list[int]
    #: None, as the odds, in a build whose screen offers the wheel alone (``wheel``).
    selector: int | None = None
    odds: list[str] | None = None
    chains: list[Chain]
    wheel: Wheel | None = None


EVENT_SCREEN = Fact(
    name="event_screen",
    at=WHOLE_FILE,
    about="the event screen's shop lineup, minigame, odds and prize chains",
    read=EventScreens(),
    gives=EventScreenRecord,
    place=Place("Events"),
)
