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

from collections.abc import Mapping

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name, Screen
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import OneOf
from idleonwikibot.facts.shapes.holes import HoleType, Int, Number, Text
from idleonwikibot.facts.shapes.inside import Every
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.ladder import AllOf, Ladder
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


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


#: The Arcade screen: the behaviour granting a bucket's reward.
SCREEN = Screen((Name("_customEvent_PachiStuff2"),))
#: A ball's entry of the screen's ``_GenINFO``, and its x.
BALL = "this._GenINFO[{}][this._DN]"
X = "this._UIinventory11[12][this._DN].get_x() / a.SCALE"
STATE = BALL.format(5)
#: A kick: the x speed, the ball's other speed, and the timer it sets.
KICKED = f"({BALL.format(3)} = $speed, {BALL.format(4)} = $_, {STATE}[0] = $time)"
KICK = OneOf((("kick", KICKED, {"speed": Number(), "time": Number()}),), key=None)
#: A ball made: pushed onto the screen's balls, then attached at its x.
MADE = '$_._UIinventory11[12].push(addImgInst("PachiBall0.png")), engine.attachImageToActor($_, $_.actor, '


def _screen(
    pieces: tuple[str | Same, ...],
    holes: Mapping[str, HoleType],
    checks: tuple[str, ...] = (),
    spread: tuple[str, ...] = (),
) -> Pieces:
    """Pieces read on the Arcade screen."""
    return Pieces(pieces, holes, anchor=SCREEN, checks=checks, spread=spread)


ARCADE_BALL = Fact(
    name="arcade_ball",
    at=WHOLE_FILE,
    about="how an Arcade ball moves and which bucket it scores in, from the Arcade screen's code",
    read=Join(
        {
            "motion": _screen(
                (
                    Same(f"{STATE}[0] = {STATE}[0] - $tick"),
                    # The launch: the first row, and the kicks drawn, the fastest first.
                    Same(f"{STATE}[1] == 0 ? ({STATE}[1] = $first, $kicks) : $_"),
                ),
                {"tick": Number(), "first": Text(), "kicks": Ladder(
                    AllOf((("random.randomInt(1, $odds) == 1", {"odds": Int()}),)), KICK, closing=(("odds", None),),
                )},
                checks=("first",),
            ),
            "rows": _screen(
                (
                    Same(f"{STATE}[1] == 0 ? ({STATE}[1] = $first, $$$) : $_"),
                    Same(f"{STATE}[1] == $last ? ({STATE}[0] = $lastTime, {STATE}[1] = 2) : ({STATE}[0] = this._GenINFO[$time], $$$)"),
                ),
                {"first": Text(), "last": Text(), "time": Pushed(real=True), "lastTime": Number()},
            ),
            "turn": _screen(
                (Same(
                    f"($chance > random.randomFloat() || $wall > {X}) ? {BALL.format(3)} = this._GenINFO[$step]"
                    f" : {BALL.format(3)} = this._GenINFO[$step] * -1"
                ),),
                {"chance": Number(), "wall": Int(), "step": Pushed(real=True)},
            ),
            "launch": _screen((Same(MADE + "$x, $_, 1)"),), {"x": Int()}),
            "drop": _screen(
                (Same(MADE + "this._TRIGGEREDtext.charAt(1) * $gap + $x, $_, 1), $$$, $_._DL2.push($time), $_._DL2.push($row)"),),
                {"x": Int(), "gap": Int(), "time": Number(), "row": Text()},
            ),
            # The jackpot's balls, each dropped, later, at one gate or, by a chance, the other.
            "jackpot": _screen(
                (Same("for ($_; $balls > i; ) { $$$dropped }"),),
                {"balls": Int(), "dropped": Every(
                    "$otherGateChance > random.randomFloat() ? $_._TRIGGEREDtext = $otherGate : $_._TRIGGEREDtext = $gate",
                    {"gate": Text(numbered="d"), "otherGate": Text(numbered="d"), "otherGateChance": Number()}, one=True,
                )},
                spread=("dropped",),
            ),
            # Each bucket's edge: below it, the ball scores the bucket the screen grants.
            "edges": Collect(
                (f"$below > {X} ? ($_._TRIGGEREDtext = $bucket, this._customEvent_PachiStuff2(), $$$) : $_",
                 f"$below > {X} && ($_._TRIGGEREDtext = $bucket, this._customEvent_PachiStuff2(), $$$)"),
                holes={"below": Int(), "bucket": Text()}, anchor=SCREEN, order=("below", "bucket"),
            ),
        },
        spread=("motion",),
    ),
    gives=ArcadeBallRecord,
    place=Place("Arcade"),
)
