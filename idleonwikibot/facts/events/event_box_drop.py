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
set) holds, or where its test holds where the code tests what it drops on.
From 1.27 the tokens drop only from a character level on:
``gates && (roll && (…), 15 <= Lv0[0]) && (tokens…)``.

The box is a literal (``"Quest109"``) up to 1.09; from 1.09a it is the
``Event_BoxDrop`` name (``x._customBlock_RunCodeOfType("Event_BoxDrop")``),
which ``event_names`` reads. The roll's bound is kept as the code writes it
and, where it has the shape every archived build uses
(``Math.max(a, a + Math.round(b*Math.floor(L/c) + d*Math.floor(L/e)))``), as its
numbers.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.composite import Entry, OneOf, Within
from idleonwikibot.facts.shapes.holes import HoleType, Int, Number, Raw, Text
from idleonwikibot.facts.shapes.inside import Every, Items, Readings
from idleonwikibot.facts.shapes.payouts import Box, CodePlace, Raised, SlotSets
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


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
    unless: str | None = None
    when: str | None = None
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
    #: The level the tokens beside the roll drop from; None where they drop at any level.
    tokens_from_level: int | None = None


#: The kill handler's chain: the gates, the roll, the drop and what it does
#: beside, then the tokens dropped beside the roll on any kill the gates pass.
CHAIN = (
    "$$${gates} && (random.randomInt(1, $one_in) == 1 && (DropSomething($box, $$$), $$$on_drop, "
    "$at == OptionsListAccount[$slot] && $raises), $$$tokens)"
)
#: The same, where the tokens beside the roll drop only from a level on (1.27 on).
LEVELLED = (
    "$$${gates} && (random.randomInt(1, $one_in) == 1 && (DropSomething($box, $$$), $$$on_drop, "
    "$at == OptionsListAccount[$slot] && $raises), Lv0[0] >= $tokens_from_level) && $tokens"
)
#: Each form of the chain, newest first, with the holes only it has.
CHAINS: tuple[tuple[str, dict[str, HoleType]], ...] = ((LEVELLED, {"tokens_from_level": Int()}), (CHAIN, {}))
#: A roll's bound, ``max(a, round(b * floor(L / c) + ...) + a)``, ``L`` the level or the level held under a cap.
BOUND = OneOf((
    ("steps", "max($at_least, round($steps) + $base)", {
        "at_least": Int(), "base": Int(),
        "steps": Every("floor($level / $per_levels) * $times", {
            "times": Int(), "per_levels": Int(),
            "level": OneOf((("capped", "min($cap, Lv0[0])", {"cap": Number()}), ("level", "Lv0[0]", {})), key=None),
        }, shared=("level",), into="steps"),
    }),
    ("other", "$_", {}),
), key=None)


def _terms(shape: Json) -> dict[str, Json] | None:
    """The bound's numbers, where it is the steps' shape and starts where it floors."""
    if not shape:
        return None
    bound = table(shape)
    if bound["at_least"] != bound["base"]:
        return None
    cap = table(bound, "steps", "level").get("cap")
    return {"at_least": bound["at_least"], "base": bound["base"], "steps": table(bound["steps"])["steps"],
            **({"level_cap": cap} if cap is not None else {})}


def _record(values: dict[str, Json]) -> Record:
    """The drop's record, its bound's numbers read from its shape."""
    return {**values, "one_in_terms": _terms(values["one_in_terms"])}


EVENT_BOX_DROP = Fact(
    name="event_box_drop",
    at=WHOLE_FILE,
    about="the event box monsters drop: its gates, roll, daily cap and the tokens beside it",
    read=Variants(tuple(Pieces(
        (chain.format(gates="gates"), chain.format(gates="gated")),
        {**extra,
            "gates": Readings({"place": CodePlace(), "gates": Items(Raw())}),
            "one_in": Readings({"one_in": Raw(uncast=True), "one_in_terms": BOUND}),
            # The daily cap and the level the gates hold the drop to.
            "gated": Readings({
                "caps": Items(OneOf((("cap", "$below > OptionsListAccount[$slot]", {"slot": Int(), "below": Int()}),),
                                    key=None, ordered=True), skip=True),
                "level_above": Entry(Within("Lv0[0] > $level_above", {"level_above": Int()}, absent=True), "level_above"),
            }),
            "box": Box(),
            "on_drop": Raised(),
            "at": Int(), "slot": Int(), "raises": Raised(),
            # Each token beside the roll, and the test that withholds it or that it drops on.
            "tokens": Items(Readings({
                "item": Entry(Within("DropSomething($item, $$$)", {"item": Text()}), "item"),
                "test": OneOf((("unless", "$unless || $_", {"unless": Raw()}),
                               ("when", "$when && $_", {"when": Raw()})), key=None),
                "sets": SlotSets(),
            }, spread=("test",)), skip=True),
        },
        anchor=Name("_customBlock_eventStatus"),
        layout={"at_cap": ("slot", "at", "raises")},
        spread=("gates", "one_in", "gated", "box"),
        record=_record,
    ) for chain, extra in CHAINS)),
    gives=EventBoxDropRecord,
    place=Place("Events"),
)
