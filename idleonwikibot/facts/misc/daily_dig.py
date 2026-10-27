"""The Daily Dig: what each kind of buried treasure pays, and the server fields it reads.

Typing ``dig`` in chat while an event runs (``ActorEvents_91`` in 1.22) reads
the server string ``EventFun``, split on commas, and tests the player against
it: the treasure's id, map, node and position, then its **kind**, field 4, and
its **amount**, field 5::

    if (0 == Math.floor(EventFun[4] / 1)) for (e = 0; 25 > e;) DropSomething("PremiumGem", Math.floor(EventFun[5] / 25), …)
    else 1 == Math.floor(EventFun[4] / 1) ? (OptionsListAccount[325] += EventFun[5]) : …

The day's values are the server's, not the build's. What the build holds is
the meaning of each kind: what it drops or raises, and how the amount is
spent. Each payout is kept as the code writes it, with every read of a field
shown as ``EventFun[n]``; the tests on the way to the treasure are kept the same
way.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.dig import DailyDig
from idleonwikibot.models._core.base import Model


class Drop(Model):
    """One of ``Kind.drops``."""

    item: str | None = None
    quantity: str
    times: int
    item_from: str | None = None


class Kind(Model):
    """One of ``DailyDigRecord.kinds``."""

    kind: int
    drops: list[Drop]
    raises: dict[str, str]


class DailyDigRecord(Model):
    """The ``daily_dig`` record."""

    place: str
    kind_field: int
    fields_read: list[int]
    kinds: list[Kind]


DAILY_DIG = Fact(
    name="daily_dig",
    at=WHOLE_FILE,
    about="the Daily Dig: what each kind of treasure pays, by the server's EventFun fields",
    read=DailyDig(),
    gives=DailyDigRecord,
)
