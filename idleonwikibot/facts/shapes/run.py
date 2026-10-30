"""The run shape: the game's own code run with chosen inputs, its outputs kept.

Some tables are a formula the game runs per row: the Jade Emporium charges
``EmporiumCost`` for each place an upgrade sits at, and the price list is that
branch run at every place ``AvailableEmporiumPurchases`` counts. ``Run``
declares the code to run, the inputs it is run with, and the calls it may make;
each combination of inputs is one :class:`Outcome`.

**The code is run, never restated**, by the evaluator
(:class:`~core.extract.evaluate.Evaluator`), with ``calls`` standing in for the
functions it may call. Code that reads anything else refuses, naming the inputs
it was run with: a price computed from a guessed term would read as the game's.

A run whose outcome turns on a random draw is read by the roll engine
(:mod:`core.extract.rolls`), which follows every draw to each outcome.
"""

from __future__ import annotations

import itertools
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import branch_value, literal
from idleonwikibot.core.extract.errors import UnknownIdentifier, UnsupportedConstruct
from idleonwikibot.core.extract.evaluate import Evaluator
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.rule_expressions import find_branch
from idleonwikibot.core.extract.values import json_of


@dataclass(frozen=True, slots=True)
class BranchOf:
    """The branch ``key`` of the dispatch function the fact is pointed at."""

    key: str

    def code(self, body: Node, source: bytes) -> tuple[Node, tuple[str, ...]]:
        """The expression the branch returns, and the inputs it takes.

        Raises:
            FactNotFound: If no branch has the key, or it returns nothing.
        """
        return branch_value(body, source, self.key), find_branch(body, source, self.key).params


@dataclass(frozen=True, slots=True)
class Count:
    """The inputs ``0`` to ``n - 1``, ``n`` the whole number a branch returns."""

    of: BranchOf

    def values(self, body: Node, source: bytes) -> range:
        """Every input the count gives.

        Raises:
            FactNotFound: If the branch returns anything but a whole number.
        """
        count = literal(branch_value(body, source, self.of.key), source)
        if isinstance(count, bool) or not isinstance(count, int):
            raise FactNotFound(f"{self.of.key} returns {count!r}, not a count")
        return range(count)


#: The values one input is run with: a count, or the values themselves.
type Inputs = Count | Sequence[Json]


@dataclass(frozen=True, slots=True)
class Outcome:
    """One run: the inputs it was given, in order, and the value it gave."""

    inputs: tuple[Json, ...]
    value: Json


@dataclass(frozen=True, eq=False)
class Run:
    """Code run once per combination of its inputs, as one record. Compared
    and hashed as itself."""

    code: BranchOf
    #: The values of each input the code takes, in the order it takes them.
    inputs: tuple[Inputs, ...] = ()
    #: The functions the code may call, by name; ``Math`` is the namespace.
    calls: Mapping[str, Callable[..., Json]] = field(default_factory=dict)
    #: The record from the outcomes, in input order; None is the outcomes'
    #: values as a list.
    record: Callable[[list[Outcome]], Record] | None = field(default=None)

    def __call__(self, node: Node, source: bytes) -> Record:
        outcomes = self.outcomes(node, source)
        if self.record is not None:
            return self.record(outcomes)
        return {"values": [one.value for one in outcomes]}

    def outcomes(self, node: Node, source: bytes) -> list[Outcome]:
        """Every run, in the order of its inputs.

        Raises:
            FactNotFound: If the code is missing, takes fewer inputs than given,
                or reads anything but its inputs and ``calls``.
        """
        code, names = self.code.code(node, source)
        if len(names) < len(self.inputs):
            raise FactNotFound(f"{self.code.key} takes {list(names)}, not {len(self.inputs)} inputs")
        grids = [one.values(node, source) if isinstance(one, Count) else one for one in self.inputs]
        found: list[Outcome] = []
        for given in itertools.product(*grids):
            scope: dict[str, Evaluated] = dict(zip(names, given, strict=False))
            scope["Math"] = {}
            try:
                value = Evaluator(scope=scope, collectors=dict(self.calls)).evaluate(code)
            except (UnsupportedConstruct, UnknownIdentifier, KeyError, IndexError, TypeError) as error:
                raise FactNotFound(f"{self.code.key} does not run for {given}: {error}") from error
            found.append(Outcome(tuple(given), json_of(value)))
        return found
