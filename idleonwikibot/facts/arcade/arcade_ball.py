"""How an Arcade ball moves, from the Arcade screen's own code.

The screen moves each ball itself, a frame at a time: its x moves by its x
speed, and a timer counts down. When the timer runs out the ball's state
moves on:

- **state 0, the launch**: a kick, drawn once (``1==randomInt(1,8)`` the
  fastest, else ``1==randomInt(1,3)``, else the slowest), sets the x speed and
  the timer, and the state becomes the first row (``1a``);
- **a row** (``1a`` to ``1j``): the ball goes right (``+step``) when
  ``.525>randomFloat()`` or it is left of the wall (``60>x``), else left; the
  timer is the row time, or the last row's own time; the state moves to the
  next row, or after the last to 2;
- **state 2**: the ball scores in the bucket its x falls below the edge of
  (``190>x`` is the first, ``a0``); past the last edge it scores nothing.

A launched ball starts at the launcher's x with no x speed; a portal's ball
drops at its gate's x (``225+132*gate``) with no x speed, on its own timer, at
a later row. The jackpot drops that many balls, each at one of two gates.
The constants are the screen's ``_GenINFO`` entries, read from its ``init``.

Each rule is read by a pattern on the screen's canonical tree.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.arcade_ball import ArcadeBall
from idleonwikibot.models._core.base import Model


class Kick(Model):
    """One of ``ArcadeBallRecord.kicks``."""

    odds: int | None
    speed: float
    time: float


class Rows(Model):
    """``ArcadeBallRecord.rows``."""

    first: str
    last: str
    time: float
    last_time: float


class Turn(Model):
    """``ArcadeBallRecord.turn``."""

    chance: float
    wall: int
    step: float


class Launch(Model):
    """``ArcadeBallRecord.launch``."""

    x: int


class Drop(Model):
    """``ArcadeBallRecord.drop``."""

    x: int
    gap: int
    time: float
    row: str


class Jackpot(Model):
    """``ArcadeBallRecord.jackpot``."""

    balls: int
    gate: int
    other_gate: int
    other_gate_chance: float


class Edge(Model):
    """One of ``ArcadeBallRecord.edges``."""

    below: int
    bucket: str


class ArcadeBallRecord(Model):
    """The ``arcade_ball`` record."""

    tick: float
    kicks: list[Kick]
    rows: Rows
    turn: Turn
    launch: Launch
    drop: Drop
    jackpot: Jackpot
    edges: list[Edge]


ARCADE_BALL = Fact(
    name="arcade_ball",
    at=WHOLE_FILE,
    about="how an Arcade ball moves and which bucket it scores in, from the Arcade screen's code",
    read=ArcadeBall(),
    gives=ArcadeBallRecord,
)
