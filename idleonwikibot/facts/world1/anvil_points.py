"""What each Anvil point costs, from the game's threshold chain.

The monster drop an Anvil point is bought with is in no data section. It is the
``Costs2TypeAnvilPA`` branch of ``_customBlock_RunCodeOfType``: a chain of
thresholds on the points already bought (``AnvilPAstats[2]``), each naming the
item below it and a last item for everything past the final threshold::

    5 > P ? "Grasslands1" : 15 > P ? "Grasslands2" : ... : "GalaxyC4"

The quantity of that item each point costs is a formula
(``AnvilProduceStats("Costs2")``) and is not read here.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import branch_value, threshold_chain
from idleonwikibot.core.extract.facts import Block, Fact, Record
from idleonwikibot.models.base import Model

#: The dispatch function and the branch the chain is.
BLOCK, KEY = "RunCodeOfType", "Costs2TypeAnvilPA"


def read_anvil_costs(body: Node, source: bytes) -> Record:
    """The chain, as the item below each threshold of points bought.

    Raises:
        FactNotFound: If the branch is missing or is not a threshold chain.
    """
    return threshold_chain(branch_value(body, source, KEY), source)


class Step(Model):
    """One of ``AnvilPointCostsRecord.steps``."""

    below: float | None
    value: str


class AnvilPointCostsRecord(Model):
    """The ``anvil_point_costs`` record."""

    reads: str
    steps: list[Step]


ANVIL_POINT_COSTS = Fact(
    name="anvil_point_costs",
    at=Block(BLOCK),
    about="the monster drop each Anvil point costs, by points already bought",
    read=read_anvil_costs,
    gives=AnvilPointCostsRecord,
)
