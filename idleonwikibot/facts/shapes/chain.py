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

import json
import math
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from itertools import pairwise

from tree_sitter import Node

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.values import json_of
from idleonwikibot.core.logic.canonical import Canon, number_value, text
from idleonwikibot.core.logic.run_rule import RuleRefused, RuleRunner
from idleonwikibot.core.logic.term_names import term_name
from idleonwikibot.facts.shapes.anchors import Anchor, Literal, scopes

#: The comparisons a step is written with, after canonical order faced them.
STEPS = frozenset({">", ">="})

#: Points between two steps the chain is run at, as shares of the gap.
BETWEEN = (0.25, 0.5, 0.75)


@dataclass(frozen=True, slots=True)
class Step:
    """One band of a chain: the value below ``below``; None is the last band."""

    below: float | None
    value: Json


@dataclass(frozen=True, slots=True)
class ChainRead:
    """What running a chain gave."""

    #: The input, as the bundle writes it.
    reads: str
    #: The input's minifier-proof name, as a rule's binding names it.
    term: str
    steps: tuple[Step, ...]


@dataclass(frozen=True, eq=False)
class Chain:
    """A threshold chain, run over its input. Compared and hashed as itself.

    With ``holds``, the chain is the one around that string -- a value one of
    its arms gives -- inside the scopes of ``anchor``: the Birthday gift's
    chain is the one giving ``"ResetFrag"`` in the function that tests
    ``"Gift"``, while ``"ResetFrag"`` alone is in two chains. With an anchor
    alone, the chain around the anchor. With neither, the node the fact is
    pointed at.
    """

    anchor: Anchor | None = None
    #: A string one of its arms gives, or a number it tests or gives.
    holds: str | float | None = None
    #: The steps alone under this name; None is ``{"reads", "steps"}``.
    into: str | None = None
    #: What each step names its value.
    value: str = "value"

    def __call__(self, node: Node, source: bytes) -> Record:
        read = run_chain(find_chain(node, source, self.anchor, self.holds), node, source)
        steps: list[Json] = [{"below": one.below, self.value: one.value} for one in read.steps]
        return {self.into: steps} if self.into is not None else {"reads": read.reads, "steps": steps}


def find_chain(node: Node, source: bytes, anchor: Anchor | None, holds: str | float | None) -> Canon:
    """The chain a reader with this ``anchor`` and ``holds`` reads, in the scopes under ``node``.

    Raises:
        FactNotFound: If the anchor is absent, or the chain is not one.
    """
    trees = scopes(node, source, anchor)
    if not trees:
        raise FactNotFound(f"{anchor} is not in this build")
    if holds is not None:
        return chain_holding(holds, trees)
    if isinstance(anchor, Literal):
        return chain_holding(anchor.value, trees)
    return trees[0]


def chain_holding(value: str | float, trees: list[Canon]) -> Canon:
    """The one chain in ``trees`` around the literal ``value``: a string, or a
    number (``1e-8``, a chain's first threshold).

    Raises:
        FactNotFound: If the string sits in no chain, or in two.
    """
    found: dict[tuple[int, int], Canon] = {}
    for tree in trees:
        for node in tree.walk():
            if node.kind in {"str", "num"} and node.value == value:
                chain = chain_around(tree, node.start, node.end)
                if chain is not None:
                    found[(chain.start, chain.end)] = chain
    if len(found) != 1:
        raise FactNotFound(f"{json.dumps(value)} sits in {len(found)} threshold chains, not one")
    return next(iter(found.values()))


def chain_around(tree: Canon, start: int, end: int) -> Canon | None:
    """The outermost ternary of the chain holding the code at ``start..end``.

    A chain is ternaries nested in each other's arms: ``5>P?A:15>P?B:C``, or
    the Birthday gift's ``4>N?(...):10>N?(...):...``. Climbing from the code,
    the chain's root is the last ternary before something that is not one.
    """
    path: list[Canon] = []
    node: Canon | None = tree
    while node is not None:
        path.append(node)
        node = next((one for one in node.children if one.start <= start and end <= one.end), None)
    ternaries = [at for at, one in enumerate(path) if one.kind == "ternary"]
    if not ternaries:
        return None
    at = ternaries[-1]
    while at > 0 and path[at - 1].kind == "ternary" and path[at] is not path[at - 1].children[0]:
        at -= 1
    return path[at]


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

    def at(value: float) -> Json:
        try:
            return json_of(_ChainRunner({term: value}).evaluate(code))
        except (RuleRefused, ExtractionError, KeyError, IndexError, TypeError, ZeroDivisionError) as error:
            raise FactNotFound(f"the chain cannot be run at {term} = {value}: {error}") from error

    steps = _steps(sorted(thresholds), at)
    raw = source[subject_code.start_byte : subject_code.end_byte].decode("utf-8", "replace")
    return ChainRead(reads=raw, term=term, steps=tuple(steps))


class _ChainRunner(RuleRunner):
    """The rule runner, with an arm that assigns its value read as that value.

    ``4>N?DummyText="ResetFrag":...`` gives "ResetFrag": the chain chooses what
    is assigned, and where it is assigned is the same for every arm.
    """

    def _eval_assignment_expression(self, node: Node) -> Evaluated:
        return self.evaluate(self._field(node, "right"))


def _steps(thresholds: list[float], at: Callable[[float], Json]) -> list[Step]:
    """The bands, checked at points between every two thresholds and outside them."""
    steps = [
        Step(threshold, at(math.nextafter(threshold, -math.inf)))
        for threshold in thresholds
        if at(math.nextafter(threshold, -math.inf)) != at(threshold)
    ]
    steps.append(Step(None, at(thresholds[-1])))

    def banded(point: float) -> Json:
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


def limit_nodes(chain: Canon) -> list[Canon]:
    """The numbers the chain's input is compared against, as the code writes
    them, in the order written."""
    subject, _thresholds = _subject(chain)
    limits = []
    for one in chain.walk():
        if one.kind != "binary" or one.label not in STEPS:
            continue
        first, second = one.children
        limit, term = (first, second) if first.kind == "num" else (second, first)
        if limit.kind == "num" and term.digest == subject.digest:
            limits.append(limit)
    return sorted(limits, key=lambda one: one.start)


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
