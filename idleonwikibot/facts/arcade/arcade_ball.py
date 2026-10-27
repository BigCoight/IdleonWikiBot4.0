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

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.anchors import Name, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.links import number_of, read_on
from idleonwikibot.models._core.base import Model

#: The event the screen grants a bucket's reward with: it names the screen.
ANCHOR = "_customEvent_PachiStuff2"


def _ball(at: int) -> str:
    """The ball's entry ``at`` of the screen's ``_GenINFO``."""
    return f"this._GenINFO[{at}][this._DN]"


X = "this._UIinventory11[12][this._DN].get_x() / a.SCALE"
NUMBER = Number(-1e12, 1e12)
COUNT = Int(0, 10**6)
KICKED = f"({_ball(3)} = $speed, {_ball(4)} = $_, {_ball(5)}[0] = $time)"
KICK_HOLES = {"speed": NUMBER, "time": NUMBER}

PATTERNS: dict[str, tuple[str, dict[str, Any]]] = {
    "tick": (f"{_ball(5)}[0] = {_ball(5)}[0] - $tick", {"tick": NUMBER}),
    "kick": (f"random.randomInt(1, $odds) == 1 ? {KICKED} : $_", {"odds": COUNT, **KICK_HOLES}),
    "firstRow": (f"{_ball(5)}[1] == 0 ? ({_ball(5)}[1] = $first, $$$) : $_", {"first": Text()}),
    "turn": (
        f"($chance > random.randomFloat() || $wall > {X}) ? {_ball(3)} = this._GenINFO[$step]"
        f" : {_ball(3)} = this._GenINFO[$step] * -1",
        {"chance": NUMBER, "wall": COUNT, "step": COUNT},
    ),
    "lastRow": (
        f"{_ball(5)}[1] == $last ? ({_ball(5)}[0] = $time, {_ball(5)}[1] = 2) : ({_ball(5)}[0] = this._GenINFO[$at], $$$)",
        {"last": Text(), "time": NUMBER, "at": COUNT},
    ),
    "jackpot": (
        "$chance > random.randomFloat() ? $_._TRIGGEREDtext = $other : $_._TRIGGEREDtext = $gate",
        {"chance": NUMBER, "other": Text(), "gate": Text()},
    ),
}
#: A ball made: pushed onto the screen's balls, then attached at its x.
MADE = '$_._UIinventory11[12].push(addImgInst("PachiBall0.png"))'
LAUNCH = ("engine.attachImageToActor($_, $_.actor, $x, $y, 1)", {"x": COUNT, "y": COUNT})
DROP = ("engine.attachImageToActor($_, $_.actor, this._TRIGGEREDtext.charAt(1) * $gap + $x, $y, 1)",
        {"gap": COUNT, "x": COUNT, "y": COUNT})
DROP_TIME = ("$_._DL2.push($time)", {"time": NUMBER})
DROP_ROW = ("$_._DL2.push($row)", {"row": Text()})
#: A bucket's edge: below it, the ball scores the bucket.
EDGES = (
    (f"$below > {X} ? ($_._TRIGGEREDtext = $bucket, $$$) : $_", {"below": COUNT, "bucket": Text()}),
    (f"$below > {X} && ($_._TRIGGEREDtext = $bucket, $$$)", {"below": COUNT, "bucket": Text()}),
)


def _all(screen: Canon, name: str) -> list[dict[str, Any]]:
    wanted, holes = PATTERNS[name]
    return [found for one in screen.walk() if (found := read_on(wanted, one, holes)) is not None]


def _one(screen: Canon, name: str) -> dict[str, Any]:
    distinct = {tuple(sorted(one.items())) for one in _all(screen, name)}
    if len(distinct) != 1:
        raise FactNotFound(f"the arcade ball's {name} rule is found {len(distinct)} ways, not one")
    return dict(distinct.pop())


def _screen(root: Node, source: bytes) -> Node:
    """The object one of whose keys is the grant event: the Arcade screen."""
    objects = {(pair.parent.start_byte, pair.parent.end_byte): pair.parent
               for one in occurrences(root, source, Name(ANCHOR))
               if (pair := one.parent) is not None and pair.type == "pair" and pair.child_by_field_name("key") == one
               and pair.parent is not None and pair.parent.type == "object"}
    if len(objects) != 1:
        raise FactNotFound(f"{ANCHOR} is in {len(objects)} objects, not one")
    return next(iter(objects.values()))


def _constants(screen: Canon) -> list[float | None]:
    """The screen's ``_GenINFO`` as its ``init`` builds it, one pushed value each."""
    ordered = sorted(screen.walk(), key=lambda one: one.start)
    built = next((one for one in ordered if read_on("this._GenINFO = []", one, {}) is not None), None)
    if built is None:
        raise FactNotFound("the arcade screen's init does not build _GenINFO")
    return [
        number_of(one.children[-1]) for one in ordered
        if one.start >= built.end and one.kind == "method" and one.label == "push" and one.children
        and read_on("this._GenINFO.push($_)", one, {}) is not None
    ]


def _kicks(screen: Canon) -> list[dict[str, float | None]]:
    """Each kick, the fastest first, then the kick the last chance leaves."""
    kicks = sorted({(one["odds"], one["speed"], one["time"]) for one in _all(screen, "kick")}, key=lambda one: -one[1])
    last = {
        (found["speed"], found["time"]) for one in screen.walk() if one.kind == "ternary" and len(one.children) == 3
        and read_on(PATTERNS["kick"][0], one, PATTERNS["kick"][1]) is not None
        and (found := read_on(KICKED, one.children[2], KICK_HOLES)) is not None
    }
    if len(last) != 1:
        raise FactNotFound(f"the arcade ball's lastKick rule is found {len(last)} ways, not one")
    speed, time = last.pop()
    return [*({"odds": odds, "speed": fast, "time": lasting} for odds, fast, lasting in kicks),
            {"odds": None, "speed": speed, "time": time}]


def _made(screen: Canon) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Each ball the screen makes: launched (at a number) or dropped (at a gate)."""
    launched, dropped = [], []
    for listed in (one for one in screen.walk() if one.kind == "seq"):
        items = list(listed.children)
        for at, one in enumerate(items[:-1]):
            if read_on(MADE, one, {}) is None:
                continue
            if (launch := read_on(LAUNCH[0], items[at + 1], LAUNCH[1])) is not None:
                launched.append({"x": launch["x"]})
            elif (drop := read_on(DROP[0], items[at + 1], DROP[1])) is not None:
                after = items[at + 2:]
                for step, pushed in enumerate(after[:-1]):
                    time = read_on(DROP_TIME[0], pushed, DROP_TIME[1])
                    row = read_on(DROP_ROW[0], after[step + 1], DROP_ROW[1])
                    if time is not None and row is not None:
                        dropped.append({"x": drop["x"], "gap": drop["gap"], "time": time["time"], "row": row["row"]})
                        break
    return launched, dropped


def _jackpot(screen: Canon) -> dict[str, Any]:
    found = set()
    for loop in (one for one in screen.walk() if one.kind == "for"):
        balls = next((read for one in loop.children if (read := read_on("$balls > $_", one, {"balls": COUNT}))), None)
        if balls is None:
            continue
        for one in loop.walk():
            gate = read_on(PATTERNS["jackpot"][0], one, PATTERNS["jackpot"][1])
            if gate is not None and str(gate["other"])[:1] == str(gate["gate"])[:1] == "d":
                found.add((balls["balls"], gate["chance"], gate["other"], gate["gate"]))
    if len(found) != 1:
        raise FactNotFound(f"the arcade ball's jackpot rule is found {len(found)} ways, not one")
    balls_count, chance, other, gate = found.pop()
    return {"balls": balls_count, "gate": int(gate[1:]), "otherGate": int(other[1:]), "otherGateChance": chance}


def _edges(screen: Canon) -> list[dict[str, Any]]:
    edges = []
    for one in sorted(screen.walk(), key=lambda one: one.start):
        for wanted, holes in EDGES:
            found = read_on(wanted, one, holes)
            if found is not None and str(found["bucket"])[:1] == "a" and str(found["bucket"])[1:].isdigit():
                edges.append({"below": found["below"], "bucket": found["bucket"]})
                break
    return edges


def read_arcade_ball(root: Node, source: bytes) -> Record:
    """The ball's motion: see the module's docstring.

    Raises:
        FactNotFound: If any rule is not found exactly once.
    """
    screen = canonical_of(_screen(root, source))
    constants = _constants(screen)
    turn = _one(screen, "turn")
    rows = _one(screen, "lastRow")
    launched, dropped = _made(screen)
    if len({tuple(one.items()) for one in launched}) != 1 or len({tuple(one.items()) for one in dropped}) != 1:
        raise FactNotFound("the arcade ball's launch or drop rule is not found one way")
    edges = _edges(screen)
    if not edges:
        raise FactNotFound("the arcade ball's bucket edges are not found")
    step_at, row_time_at = turn["step"], rows["at"]
    step = constants[step_at] if step_at < len(constants) else None
    row_time = constants[row_time_at] if row_time_at < len(constants) else None
    if step is None or row_time is None:
        raise FactNotFound(f"the arcade screen's _GenINFO[{step_at}] or [{row_time_at}] is no number")
    return {
        "tick": _one(screen, "tick")["tick"],
        "kicks": _kicks(screen),
        "rows": {"first": _one(screen, "firstRow")["first"], "last": rows["last"], "time": row_time,
                 "lastTime": rows["time"]},
        "turn": {"chance": turn["chance"], "wall": turn["wall"], "step": step},
        "launch": launched[0],
        "drop": dropped[0],
        "jackpot": _jackpot(screen),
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
