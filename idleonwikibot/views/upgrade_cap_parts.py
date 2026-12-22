"""Each place the game reads one upgrade's amount under a cap, with the shape that place grows in.

An upgrade's amount can be read in several places, each capped on its own: Minehead's Bettah
Numbahs lifts a tile's starting number (``min(12, amount / 150)``) and adds to each step-up chance
(``min(.06, amount / 2000)`` and ``min(.5, amount / (amount + 1500) * .5)``). Each such place is a
:class:`Part`: its cap, the amount it meets the cap at (None where it never does), and its value
before the cap as a shape of the amount, fitted by running it (:func:`capped_run`)
and checked at a third amount: ``base + per × amount``, or ``base + most × amount ÷ (amount + half)``.
A place that is neither has no shape, and a page that would write it refuses.

A capped expression is run in the build's environment (a fresh account: every other bonus at its
new-account value, every other upgrade at none) with the upgrade's amount set, and the amount at
which the cap is reached is found by halving (:func:`solved`): ``min`` caps where the expression
first reaches ``cap``, ``max`` where it first falls to it. A random draw is set to 0, so a chance
capped at one draw caps where the chance is whole.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Protocol

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.logic.run_rule import RuleRefused, parsed_expression
from idleonwikibot.core.logic.term_names import term_name
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.models.plumbing.rules.upgrade_caps import CappedCall, UpgradeCap
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.rules.upgrade_caps_facts import UpgradeCapsFacts


class Repositories(Protocol):
    """What the caps read: one build's repositories (a subject's ``Source``)."""

    @property
    def version(self) -> Version: ...

    def repo[T: AnyRepository](self, repo_class: type[T]) -> T: ...


#: The engine's draw, as a rule names it.
DRAW = "random.randomFloat()"
#: The engine's draw, as the bundle writes it in an expression.
DRAWN = "randomFloat()"

#: The largest amount a cap is looked for below.
LARGEST = bot_parameter(1e15, why="an amount past every upgrade's reach; a cap not met below it caps nothing")
#: The halvings that find the amount a cap is met at: past a float's own precision.
HALVINGS = bot_parameter(200, why="enough halvings to reach a float's precision from LARGEST")
#: What the amount looked at grows by until a cap is met, before the halving.
GROWTH = bot_parameter(10, why="a step that brackets the cap's amount in few runs")
#: How far below the amount a cap is met at its value is looked at, as a share of that amount.
JUMP = bot_parameter(1e-9, why="a step far below any upgrade's per-level amount")
#: How far from the cap a value just below its amount may be, as a share of the cap, before the cap is a jump.
JUMP_GAP = bot_parameter(1e-3, why="a growing value is within a hair of its cap just before it; a step is a whole unit away")


def _term(expression: str, call: CappedCall) -> str:
    """The call's term name, as the rule runner names it in ``expression``."""
    _tree, node = parsed_expression(expression)
    lead = "".join((call.block, '("', call.key, '",', str(call.number)))
    for one in nodes.walk(node):
        name = term_name(one) if one.type == "call_expression" else None
        if name is not None and (name.startswith(lead + ",") or name == lead + ")"):
            return name
    raise RuleRefused("the capped expression makes no call " + lead + "...)")


def capped_run(source: Repositories, cap: UpgradeCap, call: CappedCall) -> Callable[[float], float]:
    """The capped expression's value, uncapped, at an amount of ``call``'s upgrade: every other
    upgrade it reads at a new account's amount, none, and a random draw at 0."""
    others = {"other " + str(at): _term(cap.rule.expression, one) for at, one in enumerate(cap.calls) if one != call}
    rule = GameRule(name=call.block + "." + call.key + " cap", inputs=tuple(cap.rule.inputs), statements=(),
                    expression=cap.rule.expression,
                    page_inputs={"amount": _term(cap.rule.expression, call), "draw": DRAW, **others})
    held = environment(source.repo(UpgradeCapsFacts))
    zero = dict.fromkeys(others, 0)

    def value(amount: float) -> float:
        return rule.at(held, amount=amount, draw=0, **zero)

    return value


def solved(value: Callable[[float], float], cap: UpgradeCap) -> float | None:
    """The amount at which ``cap`` is reached, or None where it caps nothing: at its cap with no
    amount, never at it, or reached by a jump (``min(1, floor(amount / 9))`` is a step the amount
    unlocks, not a limit it grows to). A chance rounded by a random draw (``floor(draw + amount /
    100)``) grows by steps only at one draw, so an expression that draws is no jump."""

    def capped(amount: float) -> bool:
        return value(amount) >= cap.cap if cap.bound == "min" else value(amount) <= cap.cap

    if capped(0):
        return None
    high = 1.0
    while not capped(high):
        high *= GROWTH
        if high > LARGEST:
            return None
    low = 0.0
    for _ in range(HALVINGS):
        middle = (low + high) / 2
        low, high = (low, middle) if capped(middle) else (middle, high)
    before = value(high * (1 - JUMP))
    jumped = abs(before - cap.cap) > JUMP_GAP * max(1.0, abs(cap.cap))
    return None if jumped and DRAWN not in cap.rule.expression else high


#: Where the shape is looked at, below the cap's amount, when the cap is never met.
LOOK = bot_parameter(1000.0, why="an amount inside every upgrade's reach")
#: The shares of the cap's amount a shape is fitted at, the last checking the fit.
SAMPLES = bot_parameter((0.25, 0.5, 0.75), why="three amounts below the cap: two fit a shape, the third checks it")
#: How near a fitted shape must come to the value at a third amount, as a share of it.
FIT = bot_parameter(1e-9, why="a float's rounding on an exact shape")


@dataclass(frozen=True, slots=True)
class Part:
    """One capped place an upgrade's amount is read: its bound and cap in the place's own units,
    the amount the cap is met at, and its shape (``per`` for a straight line, ``most`` and
    ``half`` for a value growing toward ``base + most``; all None where it is neither)."""

    bound: str
    cap: float
    reached: float | None
    base: float
    per: float | None = None
    most: float | None = None
    half: float | None = None


def _near(one: float, other: float) -> bool:
    return abs(one - other) <= FIT * max(1.0, abs(one), abs(other))


def shaped(value: Callable[[float], float], bound: str, cap: float, reached: float | None) -> Part:
    """The place's shape, fitted at :data:`SAMPLES` shares of the cap's amount (of :data:`LOOK` where
    it is never met) and checked at the last."""
    first, second, third = (share * (reached if reached is not None else LOOK) for share in SAMPLES)
    base = value(0)
    one, two, three = (value(amount) - base for amount in (first, second, third))
    if _near(two / second, one / first) and _near(three / third, one / first):
        return Part(bound, cap, reached, base, per=one / first)
    if one and two and three:
        # 1 / g = 1 / most + (half / most) / amount: a line in 1 / amount.
        slope = (1 / one - 1 / two) / (1 / first - 1 / second)
        lead = 1 / one - slope / first
        if lead and _near(1 / three, lead + slope / third):
            return Part(bound, cap, reached, base, most=1 / lead, half=slope / lead)
    return Part(bound, cap, reached, base)


def capped_parts(source: Repositories, block: str, key: str) -> Mapping[int, tuple[Part, ...]]:
    """Each upgrade's capped places by its number, in the code's order, for the system
    ``<block>("<key>", n)`` answers; a place read with another upgrade or bonus is left out
    (its cap is shared, :func:`views.upgrade_caps.upgrade_caps` names it)."""
    record = source.repo(UpgradeCapsFacts).row()
    found: dict[int, list[Part]] = {}
    for cap in [] if record is None else record.caps:
        call = cap.calls[0]
        if cap.others or any(one != call for one in cap.calls):
            continue
        if (call.block, call.key) != (block, key) or call.number is None:
            continue
        try:
            value = capped_run(source, cap, call)
            part = shaped(value, cap.bound, cap.cap, solved(value, cap))
        except RuleRefused as error:
            source.version.problem("upgrade cap part " + block + "('" + key + "', " + str(call.number) + "): " + str(error))
            continue
        if part.reached is not None or part.per is not None or part.most is not None:
            found.setdefault(call.number, []).append(part)
    return {number: tuple(parts) for number, parts in sorted(found.items())}
