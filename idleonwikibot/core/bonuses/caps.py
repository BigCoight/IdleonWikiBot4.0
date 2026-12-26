"""What a cap in the game's code holds back: each value a capped expression reads, and how much of it the cap lets count.

An expression is run with every value it reads set by hand, so no save, build or rule it calls is
needed: all but one at nothing (0), and that one grown until the cap is met. A value that then never
meets the cap is tried again with the others at 1, for one that only multiplies them. An expression
at its cap with nothing, or never at it, is not held back; nor is one a value moves to its cap in one
step (``min(1, floor(amount / 9))`` is a thing the amount unlocks). A random draw is set to 0, so a
chance capped at one draw caps where the chance is whole.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from functools import cached_property

from tree_sitter import Node

from idleonwikibot.core.bonuses.terms import Term, term_nodes
from idleonwikibot.core.extract import nodes
from idleonwikibot.core.logic.run_rule import (
    RuleRefused,
    parsed_expression,
    run_supposing,
)
from idleonwikibot.core.logic.term_names import RANDOM_CALLS, term_name
from idleonwikibot.overrides.constants import bot_parameter

#: The largest amount a cap is looked for below.
LARGEST = bot_parameter(1e15, why="an amount past every bonus's reach; a cap not met below it caps nothing")
#: The halvings that find the amount a cap is met at: past a float's own precision.
HALVINGS = bot_parameter(100, why="enough halvings to reach a float's precision from LARGEST")
#: What the amount looked at grows by until a cap is met, before the halving.
GROWTH = bot_parameter(10, why="a step that brackets the cap's amount in few runs")
#: The amount a value is first looked at, and the shares of a cap's amount a straight line is checked at.
ONE = bot_parameter(1.0, why="one of whatever the bonus counts")
SHARES = bot_parameter((0.25, 0.5, 1.0), why="three amounts up to the cap: a line meets all of them")
#: How near two values are one, as a share of them.
NEAR = bot_parameter(1e-9, why="a float's rounding on an exact line")
#: How far below its amount a capped value is looked at, and how far from the cap it may then be.
JUMP = bot_parameter(1e-9, why="a step far below any bonus's amount")
JUMP_GAP = bot_parameter(1e-3, why="a growing value is within a hair of its cap just before it; a step is a whole unit away")


def near(one: float, other: float) -> bool:
    """Whether two values are the same but for a float's rounding."""
    return abs(one - other) <= NEAR * max(1.0, abs(one), abs(other))


@dataclass(frozen=True, slots=True)
class Read:
    """One value an expression reads: its term, and its name as the rule runner binds it."""

    term: Term
    name: str


def _whole_read(node: Node) -> Node:
    """``node`` with every lookup made on it (``DNSM.h.AlchBubbles`` in ``DNSM.h.AlchBubbles.h.Y4``)."""
    while node.parent is not None and node.parent.type in {"member_expression", "subscript_expression"} \
            and node.parent.child_by_field_name("object") == node:
        node = node.parent
    return node


@dataclass(frozen=True)
class CappedExpression:
    """``min(cap, expression)`` (``bound`` "min") or ``max(cap, expression)``, run with its reads set by hand."""

    expression: str
    inputs: tuple[str, ...]
    bound: str
    cap: float

    @cached_property
    def reads(self) -> tuple[Read, ...]:
        """Every value the expression reads by name, each once, in the code's order."""
        found: dict[Read, None] = {}
        _tree, root = parsed_expression(self.expression)
        for term, node in term_nodes(root, f"({self.expression});".encode()):
            name = term_name(_whole_read(node))
            if name is not None:
                found[Read(term, name)] = None
        return tuple(found)

    @cached_property
    def _set(self) -> dict[str, float]:
        """The locals, what is looked up on them (``s.h[r].h.Speed``), the actors' own values and the random
        draws, at 0: whatever the expression reads that no term names."""
        _tree, root = parsed_expression(self.expression)
        named = {one.name for one in self.reads}
        found = dict.fromkeys(self.inputs, 0.0)
        for one in nodes.walk(root):
            called = one.parent is not None and one.parent.type == "call_expression" and one.parent.child_by_field_name("function") == one
            looked_up = one.type in {"member_expression", "subscript_expression"} and not called and _whole_read(one) == one
            name = term_name(one) if looked_up or one.type == "call_expression" else None
            if name is not None and name not in named and (looked_up or name.removeprefix("random.").split("(")[0] in RANDOM_CALLS):
                found[name] = 0.0
        return found

    def value(self, amounts: Mapping[str, float], others: float = 0.0) -> float:
        """The expression, uncapped, with each read named in ``amounts`` at its amount and the rest at ``others``.

        Raises:
            RuleRefused: If it reads something with no name, or gives no number.
        """
        try:
            return run_supposing(self.expression, {**self._set, **{one.name: others for one in self.reads}, **amounts})
        except ArithmeticError as error:
            # An amount far past any real one: the number is too large to hold.
            raise RuleRefused(f"{type(error).__name__}: {error}") from error

    def _capped(self, value: float) -> bool:
        return value >= self.cap if self.bound == "min" else value <= self.cap

    def at(self, read: Read, amount: float) -> float:
        """The expression, uncapped, with ``read`` at ``amount`` and every other read at nothing."""
        return self.value({read.name: amount})

    def counted(self, read: Read, others: float = 0.0) -> float | None:
        """The most of ``read`` that counts, the other reads at ``others``; None where the cap never holds it back.

        Raises:
            RuleRefused: If the expression cannot be run.
        """
        return amount_at(lambda amount: self.value({read.name: amount}, others), self.bound, self.cap, drawn=self.drawn)

    @cached_property
    def most(self) -> float | None:
        """The most the expression comes to however large its reads grow; None where it keeps growing with them."""
        far = self.value({}, others=LARGEST)
        return far if near(far, self.value({}, others=LARGEST / GROWTH)) else None

    def reaches_most(self, read: Read) -> float | None:
        """How much of ``read`` takes the expression to its :attr:`most`, the other reads past what they add."""
        most = self.most
        return None if most is None else amount_at(lambda amount: self.value({read.name: amount}, LARGEST), "min", most)

    @property
    def drawn(self) -> bool:
        """Whether the expression holds a random draw."""
        return any(name.startswith("random.") for name in self._set)

    def adds(self, read: Read, other: Read) -> bool:
        """Whether ``read`` counts the same whatever ``other`` is: the two are summed, not multiplied."""
        alone = self.value({read.name: ONE}) - self.value({})
        beside = self.value({read.name: ONE, other.name: ONE}) - self.value({other.name: ONE})
        return near(alone, beside) and not near(alone, 0)


def amount_at(value: Callable[[float], float], bound: str, cap: float, drawn: bool = False) -> float | None:
    """The amount at which ``value`` reaches ``cap``, or None where it is there with nothing, never
    reaches it, or reaches it from nothing in one step. A value ``drawn`` at random grows by steps
    only at one draw (``floor(draw + amount / 100)`` is a chance), so its one step is no unlock."""

    def capped(amount: float) -> bool:
        return value(amount) >= cap if bound == "min" else value(amount) <= cap

    start = value(0)
    if capped(0):
        return None
    slope = value(ONE) - start
    line = (cap - start) / slope if slope else 0
    if line > 0 and all(near(value(line * share), start + (cap - start) * share) for share in SHARES):
        return line
    high = ONE
    while not capped(high):
        high *= GROWTH
        if high > LARGEST:
            return None
    low = 0.0
    for _ in range(HALVINGS):
        middle = (low + high) / 2
        low, high = (low, middle) if capped(middle) else (middle, high)
    if abs(value(high * (1 - JUMP)) - cap) <= JUMP_GAP * max(1.0, abs(cap)):
        return high
    # A value that grows by steps is held back at a whole amount; one step from nothing is an unlock.
    return None if near(value(high / 2), start) and not drawn else float(math.ceil(float(f"{high:.9g}")))
