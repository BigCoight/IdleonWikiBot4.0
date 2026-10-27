"""How a game of Throwy Darts runs, read from the code that runs and draws it.

The minigame is one behaviour (``scripts.ActorEvents_510``): ``_event_Darts``
runs the throws, and the behaviour's drawing draws the board's labels and the
wind. Nothing of it is in a section. Read here, as named fields:

- **The wind.** After every ``every``-th scoring hit (the count in
  ``this._GenINFO[160]``) the wind is re-rolled::

      0 == hits % 6 && (…, chance > c.randomFloat() || no wind now
          ? (this._DN = c.randomInt(low, high),            the direction, in degrees
             this._GenINFO[152] = x, this._GenINFO[153] = y, …)
          : (this._GenINFO[152] = 0, this._GenINFO[153] = 0, …))

  ``low``, ``high``, ``x`` and ``y`` are kept as the code writes them, for a
  repository to run with the hit count bound. ``x`` and ``y`` each draw their
  own ``c.randomFloatBetween(…)``; its bounds are kept beside them.
- **What the player sees of it**: ``shown``, the expression the drawing turns
  the two components into (whole miles per hour), the bands its colour changes
  at, and the word drawn for no wind.
- **When a ring stops scoring.** ``N == hits ? (…, this._GenINFO[158] = K)``:
  from the ``N``-th scoring hit on, a throw into a ring below ``K`` is a miss.
- **The rings' points**, as the board's labels draw them: ``"+" + Math.round(f(i))``
  for ring ``i`` from the edge in.
- **The bullseye streak** (``this._GenINFO[159]``, reset by any other ring):
  every ``0 == streak % N`` test that adds lives (``this._GenINFO[146]``),
  points (``this._GenINFO[145]``) or gives an item.

**A streak reward is not exclusive.** The ninth bullseye in a row passes the
every-third test as well as the every-ninth, and the code pays both.

A shape not found exactly as above is refused.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.darts import DartsRules
from idleonwikibot.models._core.base import Model


class Wind(Model):
    """``DartsRulesRecord.wind``."""

    every: int
    new_wind_chance: float
    direction_low: str
    direction_high: str
    x: str
    y: str
    factor_low: float
    factor_high: float
    factor_term: str


class Shown(Model):
    """``DartsRulesRecord.shown``."""

    expression: str
    bands: list[float]
    none: str


class LowestRing(Model):
    """One of ``DartsRulesRecord.lowest_ring``."""

    from_hits: int
    ring: int


class Rings(Model):
    """``DartsRulesRecord.rings``."""

    count: int
    ring: str
    points: str


class Streak(Model):
    """One of ``DartsRulesRecord.streak``."""

    every: int
    lives: float
    points: float
    items: list[str]


class DartsRulesRecord(Model):
    """The ``darts_rules`` record."""

    hits: str
    wind: Wind
    shown: Shown
    lowest_ring: list[LowestRing]
    rings: Rings
    streak: list[Streak]


DARTS_RULES = Fact(
    name="darts_rules",
    at=WHOLE_FILE,
    about="Throwy Darts' wind, ring points, missed rings and bullseye streaks, from its code",
    read=DartsRules(),
    gives=DartsRulesRecord,
)
