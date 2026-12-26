"""Each place the game reads one upgrade's amount under a cap, with the shape that place grows in.

An upgrade's amount can be read in several places, each capped on its own: Minehead's Bettah
Numbahs lifts a tile's starting number (``min(12, amount / 150)``) and adds to each step-up chance
(``min(.06, amount / 2000)`` and ``min(.5, amount / (amount + 1500) * .5)``). Each such place is a
:class:`Part`: its cap, the amount it meets the cap at (None where it never does), and its value
before the cap as a shape of the amount, fitted by running it
and checked at a third amount: ``base + per × amount``, or ``base + most × amount ÷ (amount + half)``.
A place that is neither has no shape, and a page that would write it refuses.

How an expression is run, and the amount its cap is met at, is :mod:`core.bonuses.caps`.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from functools import partial
from typing import Protocol

from idleonwikibot.core.bonuses.caps import near
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.logic.term_names import called_row
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.rules.bonus_caps_facts import BonusCapsFacts


class Repositories(Protocol):
    """What the caps read: one build's repositories (a subject's ``Source``)."""

    @property
    def version(self) -> Version: ...

    def repo[T: AnyRepository](self, repo_class: type[T]) -> T: ...


#: Where the shape is looked at, below the cap's amount, when the cap is never met.
LOOK = bot_parameter(1000.0, why="an amount inside every upgrade's reach")
#: The shares of the cap's amount a shape is fitted at, the last checking the fit.
SAMPLES = bot_parameter((0.25, 0.5, 0.75), why="three amounts below the cap: two fit a shape, the third checks it")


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


def shaped(value: Callable[[float], float], bound: str, cap: float, reached: float | None) -> Part:
    """The place's shape, fitted at :data:`SAMPLES` shares of the cap's amount (of :data:`LOOK` where
    it is never met) and checked at the last."""
    first, second, third = (share * (reached if reached is not None else LOOK) for share in SAMPLES)
    base = value(0)
    one, two, three = (value(amount) - base for amount in (first, second, third))
    if near(two / second, one / first) and near(three / third, one / first):
        return Part(bound, cap, reached, base, per=one / first)
    if one and two and three:
        # 1 / g = 1 / most + (half / most) / amount: a line in 1 / amount.
        slope = (1 / one - 1 / two) / (1 / first - 1 / second)
        lead = 1 / one - slope / first
        if lead and near(1 / three, lead + slope / third):
            return Part(bound, cap, reached, base, most=1 / lead, half=slope / lead)
    return Part(bound, cap, reached, base)


def capped_parts(source: Repositories, block: str, key: str) -> Mapping[int, tuple[Part, ...]]:
    """Each upgrade's capped places by its number, in the code's order, for the system
    ``<block>("<key>", n)`` answers; a place read with another upgrade or bonus is left out
    (its cap is shared, :func:`views.upgrade_caps.upgrade_caps` names it)."""
    found: dict[int, list[Part]] = {}
    for cap in source.repo(BonusCapsFacts).numbered():
        call = called_row(str(cap.reads[0].term)) if len(cap.reads) == 1 else None
        if call is None or (call.block, call.key) != (block, key):
            continue
        try:
            part = shaped(partial(cap.at, cap.reads[0]), cap.bound, cap.cap, cap.counted(cap.reads[0]))
        except RuleRefused as error:
            source.repo(BonusCapsFacts).refused(f"upgrade cap part {cap.reads[0].term}", error)
            continue
        if part.reached is not None or part.per is not None or part.most is not None:
            found.setdefault(call.number, []).append(part)
    return {number: tuple(parts) for number, parts in sorted(found.items())}
