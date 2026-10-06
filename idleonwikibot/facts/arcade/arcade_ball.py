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
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The event the screen grants a bucket's reward with: it names the screen.
ANCHOR = "_customEvent_PachiStuff2"

BALL = r"this\._GenINFO\[{at}\]\[0\|this\._DN\]"
X = r"this\._UIinventory11\[12\]\[0\|this\._DN\]\.get_x\(\)/a\.SCALE"
NUMBER = r"-?\d*\.?\d+(?:e\d+)?"

PATTERNS = {
    "tick": rf"{BALL.format(at=5)}\[0\]=c\.asNumber\({BALL.format(at=5)}\[0\]\)-({NUMBER})",
    "kick": (rf"1==c\.randomInt\(1,(\d+)\)\?\({BALL.format(at=3)}=({NUMBER}),{BALL.format(at=4)}=({NUMBER}),"
             rf"{BALL.format(at=5)}\[0\]=({NUMBER})\)"),
    "lastKick": (rf"\({BALL.format(at=3)}=({NUMBER}),{BALL.format(at=4)}=({NUMBER}),{BALL.format(at=5)}\[0\]=({NUMBER})\)\)"
                 rf":0==\(\"\"\+h\.string\({BALL.format(at=5)}\[1\]\)\)\.indexOf\(\"1\"\)"),
    "firstRow": rf"0=={BALL.format(at=5)}\[1\]\?\({BALL.format(at=5)}\[1\]=\"(1\w)\"",
    "turn": (rf"\(({NUMBER})>c\.randomFloat\(\)\|\|(\d+)>{X}\?{BALL.format(at=3)}=this\._GenINFO\[(\d+)\]"
             rf":{BALL.format(at=3)}=-1\*c\.asNumber\(this\._GenINFO\[\3\]\)"),
    "lastRow": rf"\"(1\w)\"=={BALL.format(at=5)}\[1\]\?\({BALL.format(at=5)}\[0\]=({NUMBER}),{BALL.format(at=5)}\[1\]=2\)",
    "rowTime": rf":\({BALL.format(at=5)}\[0\]=this\._GenINFO\[(\d+)\],{BALL.format(at=5)}\[1\]=\"1\"\+",
    "launch": r"_UIinventory11\[12\]\.push\(k\._customBlock_addImgInst\(\"PachiBall0\.png\"\)\),c\.attachImageToActor\([^;]*?,e\.actor,(\d+),(\d+),1\)",
    "drop": (r"this\.actor,(\d+)\+(\d+)\*c\.asNumber\(this\._TRIGGEREDtext\.charAt\(1\)\)\|0,(\d+),1\),[^;]*?"
             rf"this\._DL2\.push\(({NUMBER})\),this\._DL2\.push\(\"(1\w)\"\)"),
    "jackpot": (r"(\d+)>t;\)i=t\+\+,c\.runLater\([^;]*?\(function\(t\)\{(" + NUMBER + r")>c\.randomFloat\(\)"
                r"\?e\._TRIGGEREDtext=\"d(\d)\":e\._TRIGGEREDtext=\"d(\d)\""),
}
EDGE = re.compile(rf"(\d+)>{X}(?:\?\(|&&\()this\._TRIGGEREDtext=\"(a\d+)\"")


def _one(name: str, text: str) -> tuple[str, ...]:
    found = re.findall(PATTERNS[name], text)
    distinct = sorted(set(found))
    if len(distinct) != 1:
        raise FactNotFound(f"the arcade ball's {name} rule is found {len(distinct)} ways, not one")
    one = distinct[0]
    return one if isinstance(one, tuple) else (one,)


def _screen(root: Node, source: bytes) -> Node:
    objects = [one["object"] for one in matches(
        root, f'((object (pair key: (property_identifier) @name)) @object (#eq? @name "{ANCHOR}"))')]
    if len(objects) != 1:
        raise FactNotFound(f"{ANCHOR} is in {len(objects)} objects, not one")
    return objects[0]


def _constants(screen: str) -> list[str]:
    """The screen's ``_GenINFO`` as its ``init`` builds it, one pushed value each."""
    start = screen.find("this._GenINFO=[]", screen.find("init:function"))
    if start < 0:
        raise FactNotFound("the arcade screen's init does not build _GenINFO")
    return re.findall(r"this\._GenINFO\.push\(((?:[^()]|\([^()]*\))*)\)", screen[start:])


def read_arcade_ball(root: Node, source: bytes) -> Record:
    """The ball's motion: see the module's docstring.

    Raises:
        FactNotFound: If any rule is not found exactly once.
    """
    screen = text_of(_screen(root, source), source)
    constants = _constants(screen)
    tick = float(_one("tick", screen)[0])
    kicks: list[dict[str, float | None]] = [{"odds": int(n), "speed": float(vx), "time": float(t)}
             for n, vx, _vy, t in sorted(set(re.findall(PATTERNS["kick"], screen)), key=lambda one: -float(one[1]))]
    last_speed, _vy, last_time = _one("lastKick", screen)
    kicks.append({"odds": None, "speed": float(last_speed), "time": float(last_time)})
    first_row = _one("firstRow", screen)[0]
    chance, wall, step_at = _one("turn", screen)
    last_row, last_row_time = _one("lastRow", screen)
    row_time_at = _one("rowTime", screen)[0]
    launch_x, _launch_y = _one("launch", screen)
    drop_x, drop_gap, _drop_y, drop_time, drop_row = _one("drop", screen)
    balls, other_gate_chance, other_gate, gate = _one("jackpot", screen)
    edges = [{"below": int(x), "bucket": bucket} for x, bucket in EDGE.findall(screen)]
    if not edges:
        raise FactNotFound("the arcade ball's bucket edges are not found")
    try:
        step, row_time = float(constants[int(step_at)]), float(constants[int(row_time_at)])
    except (IndexError, ValueError) as error:
        raise FactNotFound(f"the arcade screen's _GenINFO[{step_at}] or [{row_time_at}] is no number: {error}") from error
    return {
        "tick": tick,
        "kicks": kicks,
        "rows": {"first": first_row, "last": last_row, "time": row_time, "lastTime": float(last_row_time)},
        "turn": {"chance": float(chance), "wall": int(wall), "step": step},
        "launch": {"x": int(launch_x)},
        "drop": {"x": int(drop_x), "gap": int(drop_gap), "time": float(drop_time), "row": drop_row},
        "jackpot": {"balls": int(balls), "gate": int(gate), "otherGate": int(other_gate),
                    "otherGateChance": float(other_gate_chance)},
        "edges": edges,
    }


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
    read=read_arcade_ball,
    gives=ArcadeBallRecord,
)
