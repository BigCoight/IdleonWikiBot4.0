"""The first wave each monument reward can be offered at, from the reward rolls.

When a monument's wave ends, each of its three choices is a reward rolled as
``randomInt(0, 0 | Math.min(9, ...))``: an expression of the run's counter
(``_GenINFO[n]``, 0 on the first wave) and of ``c.randomFloat()``. The
choices are stored in ``_GenINFO[slot]``, and the screen drawing them reads
reward ``HolesInfo[32][choice + 10 * monument]``, which ties a slot to its
monument::

    Bravery: Math.min(9, 2 + (Math.min(1, w / 2) + (Math.min(3, w / 4)
             + Math.min(3, Math.floor(Math.pow(c.randomFloat(), 2) * w / 15)))))

A reward ``k`` can be offered from the first counter value at which the
expression, with ``c.randomFloat()`` at its largest (just below 1), is at
least ``k``; its wave is that counter plus 1. The record:
``{"<monument>": [first wave of reward 0, ..., of reward 9]}``.

The rolls and the screen's reads are found on the syntax tree; a roll is evaluated
on its canonical tree at each counter, the draw at its largest.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass

from pydantic import RootModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Entry, Within
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.inside import Every, Readings
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.values import dug, entries, maybe, rows, table
from idleonwikibot.repos._core.places import Place


class MonumentRewardWavesRecord(RootModel[dict[str, list[int]]]):
    """The ``monument_reward_waves`` record: each reward's first wave, by monument."""


#: How many waves are searched for a reward's first; a search limit, not the game's.
LAST_WAVE = 1000
#: ``random.randomFloat()`` at its largest: ``floor(r ** 2 * x)`` reaches ``ceil(x) - 1``.
LARGEST_RANDOM = 1 - 1e-12
#: The calls a roll may make.
CALLS: dict[str, Callable[[list[float]], float]] = {
    "min": min, "max": max, "floor": lambda values: math.floor(values[0]), "pow": lambda values: math.pow(values[0], values[1])}


def _value(node: Canon, wave: int) -> float:
    """A roll's value at counter ``wave``: numbers, ``+ - * /``, the calls above,
    a read of the run's list (the counter) and the draw, at its largest.

    Raises:
        FactNotFound: If the roll holds anything else.
    """
    if node.kind == "num" and isinstance(node.value, float):
        return node.value
    if node.kind == "binary" and node.label in {"+", "-", "*", "/"}:
        values = [_value(one, wave) for one in node.children]
        if node.label == "+":
            return sum(values)
        if node.label == "*":
            return math.prod(values)
        first, second = values
        return first - second if node.label == "-" else first / second
    if node.kind == "call" and node.label in CALLS:
        return float(CALLS[node.label]([_value(one, wave) for one in node.children]))
    said = text(node)
    if said == "random.randomFloat()":
        return LARGEST_RANDOM
    if said.startswith("this._GenINFO[") and said.endswith("]") and said[len("this._GenINFO["):-1].isdigit():
        return wave
    raise FactNotFound(f"a monument reward roll holds `{said[:60]}`, not a known shape")


@dataclass(frozen=True, slots=True)
class Peaks:
    """A hole: a roll's highest value, floored, at each counter from 0 below :data:`LAST_WAVE`."""

    def read(self, node: Canon) -> list[Json]:
        return [math.floor(_value(node, wave)) for wave in range(LAST_WAVE)]

    def describe(self) -> str:
        return "a monument reward roll"


#: Each roll, stored next in a slot of the run's list.
ROLLS = Collect(
    # Drawn again while it repeats another choice, then stored; or drawn and stored next.
    ("for ($_; $_; $_) { this._DN1 = random.randomInt(0, $roll) } this._GenINFO[$slot][$_] = this._DN1",
     "this._DN1 = random.randomInt(0, $roll), this._GenINFO[$slot][$_] = this._DN1",
     "this._DN1 = random.randomInt(0, $roll); this._GenINFO[$slot][$_] = this._DN1"),
    holes={"roll": Readings({"peaks": Peaks(),
                             "cap": Entry(Within("min($cap, $_)", {"cap": Int()}), "cap")}), "slot": Int()},
    anchor=Name("_DN1"),
)
#: Each slot the screen reads a choice from, and the reward list it reads.
SHOWN = Collect(
    "this._DN2 = this._GenINFO[$slot][$_], $shown",
    holes={"slot": Int(), "shown": Readings({
        "reads": Every("CustomLists.h.HolesInfo[32][$_]", {}, least=0),
        "offset": Entry(Within("CustomLists.h.HolesInfo[32][this._DN2 + $offset]", {"offset": Int()}, absent=True), "offset"),
    })},
    anchor=Name("_DN2"),
)


def _waves(roll: dict[str, Json]) -> list[int]:
    """The first wave each reward the roll picks among is offered at.

    Raises:
        FactNotFound: If a reward is offered at no wave searched.
    """
    highest = [dug(top, int) for top in entries(roll, "peaks")]
    out: list[int] = []
    for reward in range(dug(roll, int, "cap") + 1):
        first = next((wave for wave, top in enumerate(highest) if top >= reward), None)
        if first is None:
            raise FactNotFound(f"monument reward {reward} is offered at no wave below {LAST_WAVE}")
        out.append(first + 1)
    return out


def _record(parts: dict[str, Json]) -> Record:
    """Each monument's rewards' first waves, the monument by the reward list the screen reads for its slot.

    Raises:
        FactNotFound: If a roll's slot is read for no monument.
    """
    rolls: dict[int, dict[str, Json]] = {}
    for one in rows(parts, "rolls"):
        rolls.setdefault(dug(one, int, "slot"), table(one, "roll"))
    monuments: dict[int, int] = {}
    for one in rows(parts, "shown"):
        shown = table(one, "shown")
        if shown["reads"]:
            monuments.setdefault(dug(one, int, "slot"), (maybe(shown, int, "offset") or 0) // 10)
    found: dict[str, Json] = {str(monuments[slot]): [*_waves(roll)] for slot, roll in rolls.items() if slot in monuments}
    if not found or len(found) != len(rolls):
        raise FactNotFound(f"the monument reward rolls: {len(rolls)} rolls, {len(found)} tied to a monument")
    return dict(sorted(found.items()))


MONUMENT_REWARD_WAVES = Fact(
    name="monument_reward_waves",
    at=WHOLE_FILE,
    about="the first wave each monument reward can be offered at",
    read=Join({"rolls": ROLLS, "shown": SHOWN}, record=_record),
    gives=MonumentRewardWavesRecord,
    place=Place("The Caverns", "Monuments"),
)
