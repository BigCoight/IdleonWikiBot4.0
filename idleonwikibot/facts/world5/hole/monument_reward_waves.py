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

from pydantic import RootModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.monuments import MonumentWaves


class MonumentRewardWavesRecord(RootModel[dict[str, list[int]]]):
    """The ``monument_reward_waves`` record: each reward's first wave, by monument."""


MONUMENT_REWARD_WAVES = Fact(
    name="monument_reward_waves",
    at=WHOLE_FILE,
    about="the first wave each monument reward can be offered at",
    read=MonumentWaves(),
    gives=MonumentRewardWavesRecord,
)
