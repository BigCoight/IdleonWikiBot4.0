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
"""

from __future__ import annotations

import ast
import math
import re
from collections.abc import Callable

from pydantic import RootModel
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record

ROLL = re.compile(
    r"this\._DN1=c\.randomInt\(0,0\|(Math\.min\(9,[^;]{0,400}?)\);this\._GenINFO\[(\d+)\]\[\w\]=this\._DN1"
)
SCREEN = re.compile(
    r"this\._DN2=c\.asNumber\(this\._GenINFO\[(\d+)\]\[i\]\),this\._DT1=10==this\._DN2\?[^;]{0,200}?"
    r"HolesInfo\[32\]\[(?:0\|this\._DN2|this\._DN2\+(\d+)\|0)\]"
)
COUNTER = re.compile(r"c\.asNumber\(this\._GenINFO\[\d+\]\)")
#: The rewards a monument rolls among, and the waves searched for each.
REWARDS, LAST_WAVE = 10, 1000
#: ``c.randomFloat()`` at its largest: ``floor(r ** 2 * x)`` reaches ``ceil(x) - 1``.
LARGEST_RANDOM = 1 - 1e-12
CALLS: dict[str, Callable[..., float]] = {"min": min, "max": max, "floor": math.floor, "pow": pow}


def _evaluate(node: ast.AST, w: float) -> float:
    """The roll's expression at counter ``w``: numbers, ``+ - * /`` and the four calls above."""
    if isinstance(node, ast.Expression):
        return _evaluate(node.body, w)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.Name) and node.id in ("w", "R"):
        return w if node.id == "w" else LARGEST_RANDOM
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
        left, right = _evaluate(node.left, w), _evaluate(node.right, w)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        return left * right if isinstance(node.op, ast.Mult) else left / right
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in CALLS:
        return float(CALLS[node.func.id](*(_evaluate(one, w) for one in node.args)))
    raise FactNotFound(f"a monument reward roll holds {ast.dump(node)[:60]}, not a known shape")


def _waves(expression: str) -> list[int]:
    text = COUNTER.sub("w", expression).replace("c.randomFloat()", "R").replace("Math.", "")
    tree = ast.parse(text, mode="eval")
    highest = [math.floor(_evaluate(tree, w)) for w in range(LAST_WAVE)]
    out = []
    for reward in range(REWARDS):
        first = next((w for w, top in enumerate(highest) if top >= reward), None)
        if first is None:
            raise FactNotFound(f"monument reward {reward} is offered at no wave below {LAST_WAVE}")
        out.append(first + 1)
    return out


def _read(code: str) -> Record:
    rolls: dict[str, str] = {}
    for m in ROLL.finditer(code):
        rolls.setdefault(m.group(2), m.group(1))
    monuments: dict[str, int] = {}
    for m in SCREEN.finditer(code):
        monuments.setdefault(m.group(1), int(m.group(2) or 0) // 10)
    found = {str(monuments[slot]): _waves(rolls[slot]) for slot in rolls if slot in monuments}
    if len(found) != len(rolls) or len(found) < 3:
        raise FactNotFound(f"the monument reward rolls: {len(rolls)} rolls, {len(found)} tied to a monument")
    return dict(sorted(found.items()))


def read_monument_reward_waves(root: Node, source: bytes) -> Record:
    """``{monument: [first wave of each reward]}``, the monument by its place in ``HolesInfo[41]``.

    Raises:
        FactNotFound: If a roll or its screen is not in the shape above.
    """
    return _read(text_of(root, source))


class MonumentRewardWavesRecord(RootModel[dict[str, list[int]]]):
    """The ``monument_reward_waves`` record: each reward's first wave, by monument."""


MONUMENT_REWARD_WAVES = Fact(
    name="monument_reward_waves",
    at=WHOLE_FILE,
    about="the first wave each monument reward can be offered at",
    read=read_monument_reward_waves,
    gives=MonumentRewardWavesRecord,
)
