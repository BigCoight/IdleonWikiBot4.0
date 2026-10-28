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

The rolls and the screen's reads are found on the syntax tree; a roll is run on
its canonical tree with the counter bound and the draw at its largest.
"""

from __future__ import annotations

import math
from typing import Any

from pydantic import RootModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Entry, Within
from idleonwikibot.facts.shapes.holes import Int, Raw
from idleonwikibot.facts.shapes.inside import Every, Readings
from idleonwikibot.facts.shapes.join import Join


class MonumentRewardWavesRecord(RootModel[dict[str, list[int]]]):
    """The ``monument_reward_waves`` record: each reward's first wave, by monument."""


#: How many waves are searched for a reward's first; a search limit, not the game's.
LAST_WAVE = 1000
#: ``random.randomFloat()`` at its largest: ``floor(r ** 2 * x)`` reaches ``ceil(x) - 1``.
LARGEST_RANDOM = 1 - 1e-12
#: Each roll, stored next in a slot of the run's list.
ROLLS = Collect(
    # Drawn again while it repeats another choice, then stored; or drawn and stored next.
    ("for ($_; $_; $_) { this._DN1 = random.randomInt(0, $roll) } this._GenINFO[$slot][$_] = this._DN1",
     "this._DN1 = random.randomInt(0, $roll), this._GenINFO[$slot][$_] = this._DN1",
     "this._DN1 = random.randomInt(0, $roll); this._GenINFO[$slot][$_] = this._DN1"),
    holes={"roll": Readings({"expression": Raw(uncast=True),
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


class _Counter(list[int]):
    """The run's list, every entry the wave counter."""

    def __init__(self, wave: int) -> None:
        super().__init__()
        self.wave = wave

    def __getitem__(self, _at: Any) -> Any:
        return self.wave


def _waves(roll: dict[str, Any]) -> list[int]:
    """The first wave each reward the roll picks among is offered at.

    Raises:
        FactNotFound: If a reward is offered at no wave searched, or the roll does not run.
    """
    try:
        highest = [math.floor(run_rule(roll["expression"], bindings={"this._GenINFO": _Counter(wave),
                                                                       "random.randomFloat()": LARGEST_RANDOM}))
                   for wave in range(LAST_WAVE)]
    except RuleRefused as error:
        raise FactNotFound(f"a monument reward roll does not run: {error}") from error
    out = []
    for reward in range(roll["cap"] + 1):
        first = next((wave for wave, top in enumerate(highest) if top >= reward), None)
        if first is None:
            raise FactNotFound(f"monument reward {reward} is offered at no wave below {LAST_WAVE}")
        out.append(first + 1)
    return out


def _record(parts: dict[str, Any]) -> Record:
    """Each monument's rewards' first waves, the monument by the reward list the screen reads for its slot.

    Raises:
        FactNotFound: If a roll's slot is read for no monument.
    """
    rolls: dict[int, dict[str, Any]] = {}
    for one in parts["rolls"]:
        rolls.setdefault(one["slot"], one["roll"])
    monuments: dict[int, int] = {}
    for one in parts["shown"]:
        if one["shown"]["reads"]:
            monuments.setdefault(one["slot"], (one["shown"]["offset"] or 0) // 10)
    found = {str(monuments[slot]): _waves(roll) for slot, roll in rolls.items() if slot in monuments}
    if not found or len(found) != len(rolls):
        raise FactNotFound(f"the monument reward rolls: {len(rolls)} rolls, {len(found)} tied to a monument")
    return dict(sorted(found.items()))


MONUMENT_REWARD_WAVES = Fact(
    name="monument_reward_waves",
    at=WHOLE_FILE,
    about="the first wave each monument reward can be offered at",
    read=Join({"rolls": ROLLS, "shown": SHOWN}, record=_record),
    gives=MonumentRewardWavesRecord,
)
