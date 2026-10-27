"""World 2's islands and the Shimmer Island challenges, read from the islands' behaviour.

The islands screen (``scripts.ActorEvents_623``) builds its tables when it
starts, as pushes onto its own ``_GenINFO`` (:mod:`core.extract.pushed`), and
reads each back by index:

- ``[8]``, the islands' names, drawn with ``"ISLAND"`` after them;
- ``[7]``, what each island does;
- ``[19]`` and ``[20]``, each Shimmer challenge's sentence and the score it
  divides by.

**The costs are not a list.** Trigger ``"r"`` of ``_customEvent_IslandStuff``
counts the islands already unlocked (letters of ``OptionsListAccount[169]``)
and rebuilds ``_GenINFO[6]``, one cost per island, from that count; its
expression is stored for a repository to run. The start-up ``_GenINFO[6]`` is
replaced before it is shown. **The Shimmers a challenge awards** is the
expression that adds them to ``OptionsListAccount[173]``, stored the same way.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    matches,
    text_of,
    written,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.pushed import pushed_at, read_by_the_behaviour
from idleonwikibot.facts.rules import RuleBranch
from idleonwikibot.facts.world7.table_rules import sub_expression
from idleonwikibot.models._core.base import Model

#: The islands screen's behaviour.
ISLANDS = "scripts.ActorEvents_623"

#: The lists, by the index the behaviour reads each at.
LISTS = {"names": 8, "descriptions": 7, "challenges": 19, "thresholds": 20}


def read_island_expeditions(root: Node, source: bytes) -> Record:
    """The four lists, the cost rule and the Shimmer rule.

    Raises:
        FactNotFound: If a list is not read by the behaviour, is not a list of
            literals, or a rule is not found once.
    """
    prototype = behaviour_prototype(root, source, ISLANDS)
    found: Record = {}
    for name, index in LISTS.items():
        if not read_by_the_behaviour(prototype, source, index):
            raise FactNotFound(f"{ISLANDS} does not read _GenINFO[{index}], the {name}")
        value = pushed_at(prototype, source, index)
        if not isinstance(value, list):
            raise FactNotFound(f"_GenINFO[{index}] is pushed `{value!r}`, not the {name}")
        found = {**found, name: value}
    costs = [
        text_of(one["then"], source)
        for one in matches(
            prototype,
            "((binary_expression left: (_) @test right: (_) @then))",
        )
        if written(one["test"], source, ("_TRIGGEREDtext", ".", "indexOf", "(", '"', "r", '"'))
        and written(one["then"], source, ("_GenINFO", "[", "6", "]", "=", "this", ".", "_DL1"))
    ]
    if len(costs) != 1:
        raise FactNotFound(f"trigger r rebuilds _GenINFO[6] {len(costs)} times, not once")
    shimmers = sub_expression(
        prototype, source, "the Shimmers a challenge awards",
        ("Math", ".", "ceil"), ("OptionsListAccount", '"', ")", "[", "181"), ("_GenINFO", "[", "20"),
    )
    return {
        **found,
        "rules": {
            "costs": {"inputs": [], "statements": [], "expression": costs[0]},
            "shimmers": {"inputs": [], "statements": [], "expression": shimmers},
        },
    }


class RulesRecord(Model):
    """``IslandExpeditionsRecord.rules``."""

    costs: RuleBranch
    shimmers: RuleBranch


class IslandExpeditionsRecord(Model):
    """The ``island_expeditions`` record."""

    names: list[str]
    descriptions: list[str]
    challenges: list[str]
    thresholds: list[int | float]
    rules: RulesRecord


ISLAND_EXPEDITIONS = Fact(
    name="island_expeditions",
    at=WHOLE_FILE,
    about="World 2's islands, their costs, and the Shimmer Island challenges",
    read=read_island_expeditions,
    gives=IslandExpeditionsRecord,
)
