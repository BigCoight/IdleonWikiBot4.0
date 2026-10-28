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
from idleonwikibot.facts.shapes.anchors import Name, Screen
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import OneOf, Within
from idleonwikibot.facts.shapes.gathered import Thresholds
from idleonwikibot.facts.shapes.holes import Int, Number, Raw, Text
from idleonwikibot.facts.shapes.inside import Every, NotEmpty, Readings, Total
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.texts import Term
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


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


#: The method that runs the throws, and the behaviour that also draws the board.
RUN, SCREEN = Name("_event_Darts"), Screen(named="scripts.ActorEvents_510")
#: The draw a wind component is scaled by: its bounds, and the term naming it.
FACTOR = Readings({
    "draw": OneOf((("draw", "random.randomFloatBetween($factor_low, $factor_high)",
                    {"factor_low": Number(), "factor_high": Number()}),), key=None, ordered=True),
    "factor_term": Term(),
}, spread=("draw",))
#: The re-roll every few scoring hits, and the one draw both components scale by.
WIND = Pieces(
    (
        "$hits % $every == 0 && ($$$, ($new_wind_chance > random.randomFloat() || $_)"
        " ? (this._DN = random.randomInt($direction_low, $direction_high),"
        " this._GenINFO[152] = $x, this._GenINFO[153] = $y, $$$) : $_, $$$)",
        "this._GenINFO[152] = $factor * $$$",
        "this._GenINFO[153] = $factor * $$$",
    ),
    {"hits": Term(), "every": Int(), "new_wind_chance": Number(), "direction_low": Raw(),
     "direction_high": Raw(), "x": Raw(), "y": Raw(), "factor": FACTOR},
    anchor=RUN, spread=("factor",),
    layout={"wind": ("every", "new_wind_chance", "direction_low", "direction_high", "x", "y", "factor")},
)
#: The drawn wind: its figure, the colour bands on it, and the word for none.
SHOWN = Pieces(
    ('($$$, this._DN = $expression, $bands, this._DT = this._DN + "_mph",'
     " this._DN == 0 && ($$$, this._DT = $none), $$$)",),
    {"expression": Raw(), "bands": Thresholds(of="this._DN"), "none": Text()},
    anchor=SCREEN,
)
#: Each raise of the lowest scoring ring, at the hit count that guards it.
LOWEST_RING = Collect(
    "this._GenINFO[158] = $ring", {"ring": Int()}, anchor=RUN,
    tests=(("$from_hits == this._GenINFO[160]", {"from_hits": Int()}),), order=("from_hits", "ring"),
)
#: The board's labels, ``"+" + Math.round(points)``, drawn in a loop over the rings.
RINGS = Pieces(
    ("for ($_; $count > t; ) { $labels, $$$ }",),
    {"count": Int(), "labels": Readings({
        "ring": Within("$_ > ($ring = t++)", {"ring": Raw()}),
        "points": Within('this._DT = "+" + round($points)', {"points": Raw()}),
    }, spread=("ring", "points"))},
    anchor=SCREEN, spread=("labels",),
)


def _raised(slot: str) -> Total:
    """The sum of every ``slot = round(slot + n)`` in the code."""
    return Total(Every(f"{slot} = round({slot} + $n)", {"n": Number()}, flat=True, least=0))


#: Each bullseye streak test that pays: its lives, points and items.
STREAK = Collect(
    ("this._GenINFO[159] % $every == 0 && $paid",
     "if (this._GenINFO[159] % $every == 0 && $$$) { $$$paid }"),
    {"every": Int(), "paid": NotEmpty(Readings({
        "lives": _raised("this._GenINFO[146]"), "points": _raised("this._GenINFO[145]"),
        "items": Every("GiveItem($item, $_)", {"item": Text()}, flat=True, least=0),
    }))},
    anchor=RUN, spread=("paid",),
)


DARTS_RULES = Fact(
    name="darts_rules",
    at=WHOLE_FILE,
    about="Throwy Darts' wind, ring points, missed rings and bullseye streaks, from its code",
    read=Join({"wind": WIND, "shown": SHOWN, "lowest_ring": LOWEST_RING, "rings": RINGS, "streak": STREAK},
              spread=("wind",)),
    gives=DartsRulesRecord,
    place=Place("Minigames"),
)
