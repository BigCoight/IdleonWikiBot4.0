"""The threshold-chain shape: a chain read by running it, not by matching it.

``5>P?"Grasslands1":15>P?"Grasslands2":...:"GalaxyC4"`` is a function of one
input. Matching its spelling breaks when a patch writes ``P<5``, nests the
arms another way or splits one test in two; running it does not. So the chain
is run through the rule runner (:mod:`core.logic.run_rule`) with its input
bound: **just below each number the code compares the input against, and at
it**. Where the value changes is a step; where it does not, the number is not
a step. Between two steps the chain is run again at points no literal names,
and a value that changes there is a refusal: a threshold computed rather than
written cannot be read this way.

The input is the one term every comparison in the chain tests against a
number; a chain that tests two terms refuses, naming them.
"""

from __future__ import annotations

import math
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from itertools import pairwise
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.logic.canonical import Canon, number_value, text
from idleonwikibot.core.logic.run_rule import RuleRefused, RuleRunner, term_name
from idleonwikibot.facts.shapes.anchors import Anchor, scopes
from idleonwikibot.facts.shapes.pieces import read_piece

#: The comparisons a step is written with, after canonical order faced them.
STEPS = frozenset({">", ">="})

#: Points between two steps the chain is run at, as shares of the gap.
BETWEEN = (0.25, 0.5, 0.75)


@dataclass(frozen=True, slots=True)
class Step:
    """One band of a chain: the value below ``below``; None is the last band."""

    below: float | None
    value: Any


@dataclass(frozen=True, slots=True)
class ChainRead:
    """What running a chain gave."""

    #: The input, as the bundle writes it.
    reads: str
    #: The input's minifier-proof name, as a rule's binding names it.
    term: str
    steps: tuple[Step, ...]


def _default_record(chain: ChainRead) -> Record:
    return {
        "reads": chain.reads,
        "steps": [{"below": one.below, "value": one.value} for one in chain.steps],
    }


@dataclass(frozen=True)
class Chain:
    """A threshold chain, run over its input.

    The chain is the node the fact is pointed at, or, with ``piece``, the one
    match of that pattern near ``anchor``; its ``$chain`` hole is the chain.
    """

    anchor: Anchor | None = None
    piece: str | None = None
    #: The record from the run; None is ``{"reads", "steps"}``.
    record: Callable[[ChainRead], Record] = field(default=_default_record)

    def __call__(self, node: Node, source: bytes) -> Record:
        trees = scopes(node, source, self.anchor)
        if not trees:
            raise FactNotFound(f"{self.anchor} is not in this build")
        chain = trees[0] if self.piece is None else _hole_node(self.piece, trees)
        return self.record(run_chain(chain, node, source))


class _Whole:
    """The ``$chain`` hole's type: any code, kept as its node."""

    def read(self, node: Canon) -> Canon:
        return node

    def describe(self) -> str:
        return "the chain"


def _hole_node(piece: str, trees: list[Canon]) -> Canon:
    found = read_piece(piece, {"chain": _Whole()}, trees)
    chain = found.values["chain"]
    assert isinstance(chain, Canon)
    return chain


def run_chain(chain: Canon, within: Node, source: bytes) -> ChainRead:
    """Run ``chain`` at every number it compares its input against.

    Raises:
        FactNotFound: If the chain tests no term or two, or its value changes
            where no literal says it does, or the runner refuses it.
    """
    subject, thresholds = _subject(chain)
    code = _syntax(within, chain)
    subject_code = _syntax(within, subject)
    term = term_name(subject_code)
    if term is None:
        raise FactNotFound(f"the chain's input `{text(subject)[:80]}` has no name a rule can bind")

    def at(value: float) -> Any:
        try:
            return RuleRunner({term: value}).evaluate(code)
        except (RuleRefused, ExtractionError, KeyError, IndexError, TypeError, ZeroDivisionError) as error:
            raise FactNotFound(f"the chain cannot be run at {term} = {value}: {error}") from error

    steps = _steps(sorted(thresholds), at)
    raw = source[subject_code.start_byte : subject_code.end_byte].decode("utf-8", "replace")
    return ChainRead(reads=raw, term=term, steps=tuple(steps))


def _steps(thresholds: list[float], at: Callable[[float], Any]) -> list[Step]:
    """The bands, checked at points between every two thresholds and outside them."""
    steps = [
        Step(threshold, at(math.nextafter(threshold, -math.inf)))
        for threshold in thresholds
        if at(math.nextafter(threshold, -math.inf)) != at(threshold)
    ]
    steps.append(Step(None, at(thresholds[-1])))

    def banded(point: float) -> Any:
        return next(one.value for one in steps if one.below is None or point < one.below)

    points = [thresholds[0] - 1, thresholds[-1] + 1]
    points += [low + (high - low) * share for low, high in pairwise(thresholds) for share in BETWEEN]
    for point in points:
        if at(point) != banded(point):
            raise FactNotFound(
                f"the chain gives {at(point)!r} at {point:g}, where its steps give "
                f"{banded(point)!r}: a step no literal names"
            )
    return steps


def _subject(chain: Canon) -> tuple[Canon, set[float]]:
    """The one term the chain compares against numbers, and those numbers."""
    tested: Counter[bytes] = Counter()
    nodes: dict[bytes, Canon] = {}
    numbers: dict[bytes, set[float]] = {}
    for one in chain.walk():
        if one.kind != "binary" or one.label not in STEPS:
            continue
        limit, term = one.children
        if limit.kind != "num":
            # `P >= 15`: canonical order turns `<` round, never `>`.
            term, limit = limit, term
        if limit.kind != "num" or term.kind in {"num", "str"}:
            continue
        tested[term.digest] += 1
        nodes.setdefault(term.digest, term)
        numbers.setdefault(term.digest, set()).add(number_value(limit))
    if not tested:
        raise FactNotFound(f"`{text(chain)[:80]}` compares nothing against a number")
    if len(tested) > 1:
        named = ", ".join(f"`{text(nodes[key])[:60]}`" for key in tested)
        raise FactNotFound(f"the chain compares {len(tested)} terms against numbers: {named}")
    (key,) = tested
    return nodes[key], numbers[key]


def _syntax(within: Node, node: Canon) -> Node:
    """The syntax node a canonical node was built from."""
    found = within.descendant_for_byte_range(node.start, node.end)
    if found is None:
        raise FactNotFound(f"no code at bytes {node.start}..{node.end}")
    # A statement or the program has the span of the expression it holds.
    while found.type in {"program", "expression_statement"} and found.named_children:
        found = found.named_children[0]
    return found
