"""What a build says about its running event: the server key, the end, the names, the pity.

Three small facts, each read where the game keeps it:

- **the running event**, ``_customBlock_eventStatus``: the server key the event
  runs under (``"CropFun"==u.getServerVarLoadString("EventActive")``) and the
  epochs, in milliseconds, it compares the clock with. Each epoch is kept with
  the comparison it sits in, because which one is the start and which the end
  is the comparison's to say, not this reader's;
- **the event's names**, the ``Event_*`` branches of ``_customBlock_RunCodeOfType``
  (from 1.09a): the game's name for it, the box item and its plural, the end
  sentence, the big pet and the spectacular pet's type and cost, each the
  literal its branch returns;
- **the jackpot pity**, ``OptionsListAccount[344]``: the value it is set to, and
  where it is set and counted down.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Block, Fact
from idleonwikibot.facts.events.event_state_reader import (
    EventNames,
    EventStatus,
    JackpotPity,
)
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Epoch(Model):
    """One of ``EventStatusRecord.epochs``."""

    epoch: int
    test: str


class EventStatusRecord(Model):
    """The ``event_status`` record."""

    server_keys: list[str]
    epochs: list[Epoch]


EVENT_STATUS = Fact(
    name="event_status",
    at=Block("eventStatus"),
    about="the running event's server key and the epochs its status test compares",
    read=EventStatus(),
    gives=EventStatusRecord,
    place=Place("Events"),
)

class EventNamesRecord(Model):
    """The ``event_names`` record."""

    names: dict[str, str]


EVENT_NAMES = Fact(
    name="event_names",
    at=Block("RunCodeOfType"),
    about="the running event's names: game name, box item, sentences, pets",
    read=EventNames(),
    gives=EventNamesRecord,
    place=Place("Events"),
)

class Start(Model):
    """One of ``JackpotPityRecord.starts``."""

    value: int
    set_in: str


class JackpotPityRecord(Model):
    """The ``jackpot_pity`` record."""

    starts: list[Start]
    counts_down_in: list[str]


JACKPOT_PITY = Fact(
    name="jackpot_pity",
    at=WHOLE_FILE,
    about="the jackpot pity count's start value, and where it counts down",
    read=JackpotPity(),
    gives=JackpotPityRecord,
    place=Place("Events"),
)
