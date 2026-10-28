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
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Within
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.inside import Every, Readings
from idleonwikibot.facts.shapes.payouts import CodePlace, ServerPayout
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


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


#: The server string the dig reads, split into its fields.
FIELDS = 'engine.getServerVarLoadString("EventFun").split(",")'
#: A kind's test, ``n == floor(EventFun[field] / 1)``.
KIND = f"$kind == floor({FIELDS}[$_] / 1)"

DAILY_DIG = Fact(
    name="daily_dig",
    at=WHOLE_FILE,
    about="the Daily Dig: what each kind of treasure pays, by the server's EventFun fields",
    read=Pieces(
        (
            Same("$n == floor($read / 1)", alike=("read",)),
            Each(f"{FIELDS}[$fields_read]", distinct=True),
            "(function ($$$) { $$$dig })",
        ),
        {
            # Where the kinds are tested, and the one field every kind tests.
            "read": Readings(
                {"place": CodePlace(), "field": Within(f"{FIELDS}[$kind_field]", {"kind_field": Int()})}, spread=("field",)
            ),
            "fields_read": Int(),
            "dig": Readings({"kinds": Every(
                (f"if ({KIND}) {{ $$$arm }} else {{ $$$ }}", f"{KIND} ? $arm : $_", f"{KIND} && $arm"),
                {"kind": Int(), "arm": ServerPayout("EventFun")},
                spread=("arm",),
            )}),
            "n": Int(),
        },
        anchor=Literal("EventFun"),
        checks=("n",),
        spread=("read", "dig"),
    ),
    gives=DailyDigRecord,
    place=Place("Events"),
)
