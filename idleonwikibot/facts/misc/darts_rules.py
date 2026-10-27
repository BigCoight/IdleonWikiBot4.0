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

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    literal,
    matches,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.code_shapes import field, operator_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.logic.run_rule import term_name
from idleonwikibot.models._core.base import Model

#: The minigame's behaviour, and the method that runs its throws.
BEHAVIOUR, RUN = "scripts.ActorEvents_510", "_event_Darts"

#: The game's own state for one game, by what the code does with it.
HITS = "this._GenINFO[160]"
WIND_X, WIND_Y = "this._GenINFO[152]", "this._GenINFO[153]"
LOWEST_RING = "this._GenINFO[158]"
STREAK = "this._GenINFO[159]"
LIVES = "this._GenINFO[146]"
POINTS = "this._GenINFO[145]"

#: Where a drawing method puts the number or text it is about to draw.
DIRECTION, DRAWN = "this._DN", "this._DT"

#: The unit the drawing appends to the wind's figure.
MPH = "_mph"

_ASSIGNMENTS = "(assignment_expression left: (_) @left right: (_) @right) @all"


def read_darts_rules(root: Node, source: bytes) -> Record:
    """``{"wind", "shown", "lowest_ring", "rings", "streak"}``.

    Raises:
        FactNotFound: If the behaviour or any part is missing, or not in the
            shape the module describes.
    """
    prototype = behaviour_prototype(root, source, BEHAVIOUR)
    run = _method(prototype, source, RUN)
    return {
        "hits": HITS,
        "wind": _wind(run, source),
        "shown": _shown(prototype, source),
        "lowest_ring": _lowest_ring(run, source),
        "rings": _rings(prototype, source),
        "streak": _streak(run, source),
    }


def _method(prototype: Node, source: bytes, name: str) -> Node:
    found = [
        one["value"]
        for one in matches(prototype, "(pair key: (property_identifier) @key value: (function_expression) @value)")
        if text_of(one["key"], source) == name
    ]
    if len(found) != 1:
        raise FactNotFound(f"{BEHAVIOUR} defines {name} {len(found)} times, not once")
    return found[0]


def _assigned(scope: Node, source: bytes, target: str) -> list[Node]:
    """The right-hand sides of every ``target = …`` in ``scope``."""
    return [one["right"] for one in matches(scope, _ASSIGNMENTS) if text_of(one["left"], source) == target]


def _numbers_compared(node: Node, source: bytes, right: str) -> list[tuple[float, Node]]:
    """Every ``<number> <op> <right>`` in ``node``, with the comparison."""
    found = []
    for one in matches(node, "(binary_expression left: (number) @n right: (_) @r) @all"):
        if text_of(one["r"], source) == right:
            found.append((float(text_of(one["n"], source)), one["all"]))
    return found


def _wind(run: Node, source: bytes) -> dict[str, Any]:
    rolls = [
        one["all"]
        for one in matches(run, "(ternary_expression condition: (_) @c) @all")
        if "randomFloat()" in text_of(one["c"], source)
        and WIND_X in text_of(one["c"], source)
        and WIND_Y in text_of(one["c"], source)
    ]
    if len(rolls) != 1:
        raise FactNotFound(f"the wind is rolled in {len(rolls)} places, not one")
    roll = rolls[0]
    chance = _numbers_compared(field(roll, "condition"), source, "c.randomFloat()")
    then = field(roll, "consequence")
    angles = [unwrapped(one) for one in _assigned(then, source, DIRECTION)]
    angles = [one for one in angles if one.type == "call_expression" and "randomInt" in text_of(one, source)]
    xs, ys = _assigned(then, source, WIND_X), _assigned(then, source, WIND_Y)
    if len(chance) != 1 or len(angles) != 1 or len(xs) != 1 or len(ys) != 1:
        raise FactNotFound("the wind's roll does not set one direction and one of each component")
    low, high = field(angles[0], "arguments").named_children
    factors = {
        (float(text_of(a, source)), float(text_of(b, source)), term_name(one["call"]))
        for one in matches(then, "((call_expression function: (member_expression property: (property_identifier) @f)"
                           ' arguments: (arguments (number) @a (number) @b)) @call (#eq? @f "randomFloatBetween"))')
        for a, b in [(one["a"], one["b"])]
        if one["call"].start_byte >= xs[0].start_byte
    }
    if len(factors) != 1:
        raise FactNotFound(f"the wind's components draw {len(factors)} different factors, not one")
    factor_low, factor_high, factor_term = factors.pop()
    return {
        "every": _period(roll, source),
        "new_wind_chance": chance[0][0],
        "direction_low": text_of(low, source),
        "direction_high": text_of(high, source),
        "x": text_of(xs[0], source),
        "y": text_of(ys[0], source),
        "factor_low": factor_low,
        "factor_high": factor_high,
        "factor_term": factor_term,
    }


def _period(roll: Node, source: bytes) -> int:
    """The ``N`` of the ``0 == hits % N && (…)`` the roll runs inside."""
    node: Node | None = roll
    while node is not None:
        if node.type == "binary_expression" and operator_of(node, source) == "&&":
            test = unwrapped(field(node, "left"))
            right = field(test, "right") if test.type == "binary_expression" else None
            if right is not None and right.type == "binary_expression" and HITS in text_of(right, source):
                divisor = field(right, "right")
                if operator_of(right, source) == "%" and divisor.type == "number":
                    return int(text_of(divisor, source))
        node = node.parent
    raise FactNotFound("the wind's roll is not inside a test of the hits modulo a number")


def _shown(prototype: Node, source: bytes) -> dict[str, Any]:
    """The drawing of the wind: its figure, its colour bands, its word for none."""
    labels = [
        one for one in matches(prototype, "(binary_expression left: (_) @l right: (string) @s) @all")
        if literal(one["s"], source) == MPH and text_of(one["l"], source) == DIRECTION
    ]
    if len(labels) != 1:
        raise FactNotFound(f"the wind's figure is drawn {len(labels)} times, not once")
    drawing = labels[0]["all"]
    while drawing.parent is not None and drawing.type != "sequence_expression":
        drawing = drawing.parent
    figures = [one for one in _assigned(drawing, source, DIRECTION) if WIND_X in text_of(one, source)]
    compared = _numbers_compared(drawing, source, DIRECTION)
    bands = sorted({number for number, _ in compared} - {0.0})
    calm = [field(parent, "right") for number, test in compared if number == 0.0 and (parent := test.parent)]
    words = [
        value
        for scope in calm
        if scope is not None
        for one in _assigned(scope, source, DRAWN)
        if one.type == "string" and isinstance(value := literal(one, source), str)
    ]
    if len(figures) != 1 or not bands or len(words) != 1:
        raise FactNotFound("the wind's drawing does not compute one figure, colour bands and a word for none")
    return {"expression": text_of(figures[0], source), "bands": bands, "none": words[0]}


def _lowest_ring(run: Node, source: bytes) -> list[dict[str, int]]:
    """``[{"from_hits": 10, "ring": 1}, …]``: from that many scoring hits, rings below ``ring`` miss."""
    found = []
    for right in _assigned(run, source, LOWEST_RING):
        if right.type != "number":
            continue
        tests = _guard(right, source)
        if tests is None:
            continue
        found.append({"from_hits": tests, "ring": int(text_of(right, source))})
    if not found:
        raise FactNotFound(f"{LOWEST_RING} is never raised")
    return sorted(found, key=lambda one: one["from_hits"])


def _guard(node: Node, source: bytes) -> int | None:
    """The ``N`` of the nearest ``N == hits ? <node> : …`` or ``N == hits && <node>``; None outside one.

    A raise at the start of a game (``= 0``) has no such guard, and is not a
    threshold.
    """
    while node.parent is not None:
        parent = node.parent
        guarded = None
        if parent.type == "ternary_expression" and field(parent, "consequence") == node:
            guarded = field(parent, "condition")
        elif (
            parent.type == "binary_expression"
            and field(parent, "right") == node
            and operator_of(parent, source) == "&&"
        ):
            guarded = field(parent, "left")
        if guarded is not None:
            tests = [number for number, test in _numbers_compared(guarded, source, HITS)
                     if operator_of(test, source) == "=="]
            if len(tests) == 1:
                return int(tests[0])
        node = parent
    return None


def _rings(prototype: Node, source: bytes) -> dict[str, Any]:
    """The board's labels: ``"+" + Math.round(points)`` per ring, in a loop over the rings."""
    labels = [
        one for one in matches(prototype, "(binary_expression left: (string) @plus right: (call_expression) @points) @all")
        if literal(one["plus"], source) == "+" and text_of(one["points"], source).startswith("Math.round(")
        and _loop_of(one["all"]) is not None
    ]
    if len(labels) != 1:
        raise FactNotFound(f"the rings' points are drawn {len(labels)} times, not once")
    loop = _loop_of(labels[0]["all"])
    assert loop is not None
    counts = matches(field(loop, "condition"), "(binary_expression left: (number) @n right: (identifier) @v)")
    if len(counts) != 1:
        raise FactNotFound("the rings' loop does not run to a number")
    points = field(labels[0]["points"], "arguments").named_children[0]
    ring = _loop_variable(labels[0]["all"], source)
    return {"count": int(text_of(counts[0]["n"], source)), "ring": ring, "points": text_of(points, source)}


def _loop_of(node: Node) -> Node | None:
    while node.parent is not None:
        node = node.parent
        if node.type == "for_statement":
            return node
    return None


def _loop_variable(label: Node, source: bytes) -> str:
    """The variable the label's loop body names its ring with: ``(i = t++) < …``."""
    loop = _loop_of(label)
    body = field(loop, "body") if loop else None
    found = matches(body, "(assignment_expression left: (identifier) @v right: (update_expression)) @all") if body else []
    if len(found) != 1:
        raise FactNotFound("the rings' loop does not name its ring once")
    return text_of(found[0]["v"], source)


def _streak(run: Node, source: bytes) -> list[dict[str, Any]]:
    """Each ``0 == streak % N`` reward: the lives, points and item it adds."""
    rewards = []
    for one in matches(run, "(binary_expression left: (number) @zero right: (binary_expression left: (_) @of operator: \"%\" right: (number) @n)) @all"):
        if text_of(one["zero"], source) != "0" or STREAK not in text_of(one["of"], source):
            continue
        test = one["all"]
        if _is_negated(test, source):
            continue
        paid = _reward(_scope_of(test, source), source)
        if not any(paid.values()):
            continue
        rewards.append({"every": int(text_of(one["n"], source)), **paid})
    if not rewards:
        raise FactNotFound("no bullseye streak pays anything")
    return sorted(rewards, key=lambda reward: reward["every"])


def _is_negated(test: Node, source: bytes) -> bool:
    return operator_of(test, source) != "=="


def _scope_of(test: Node, source: bytes) -> list[Node]:
    """What runs when ``test`` holds: the rest of its ``&&``, then the ``if`` it guards."""
    scopes: list[Node] = []
    node = test
    while node.parent is not None and node.parent.type in ("binary_expression", "parenthesized_expression"):
        parent = node.parent
        if (
            parent.type == "binary_expression"
            and operator_of(parent, source) == "&&"
            and field(parent, "left") == node
        ):
            scopes.append(field(parent, "right"))
        node = parent
    if node.parent is not None and node.parent.type == "parenthesized_expression":
        node = node.parent
    if node.parent is not None and node.parent.type == "if_statement":
        scopes.append(field(node.parent, "consequence"))
    return scopes


def _reward(scopes: list[Node], source: bytes) -> dict[str, Any]:
    lives = points = 0.0
    items: list[str] = []
    for scope in scopes:
        lives += _raised(scope, source, LIVES)
        points += _raised(scope, source, POINTS)
        for one in matches(scope, "((call_expression function: (member_expression property: (property_identifier) @f)"
                           ' arguments: (arguments (string) @item . (number))) (#eq? @f "_customBlock_GiveItem"))'):
            value = literal(one["item"], source)
            if isinstance(value, str):
                items.append(value)
        if lives or points or items:
            break
    return {"lives": lives, "points": points, "items": items}


def _raised(scope: Node, source: bytes, target: str) -> float:
    """The sum of every ``target = Math.round(target + N)`` in ``scope``."""
    total = 0.0
    for right in _assigned(scope, source, target):
        found = matches(right, "(binary_expression left: (_) @was operator: \"+\" right: (number) @n)")
        total += sum(float(text_of(one["n"], source)) for one in found if target in text_of(one["was"], source))
    return total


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
    read=read_darts_rules,
    gives=DartsRulesRecord,
)
