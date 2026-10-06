"""Which mainframe node multiplies the Laboratory's jewels, and which jewels it skips.

``MainframeBonus(e)`` answers a jewel (``e`` from 100) with its value
``JewelDesc[e - 100][12]`` times a node's bonus::

    100 == e ? (... ? 2 : 1) * JewelDesc[e-100][12] * MainframeBonus(8) : ...
    : 119 == e ? JewelDesc[e-100][12]
    : JewelDesc[e-100][12] * MainframeBonus(8)

so every jewel is multiplied by node ``node`` (the Spelunker Obol) except those
answered with their value alone, ``exempt`` (jewel numbers from 0).
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.world4.jewel_rules import JewelRules

VALUE = r"c\.asNumber\(a\.engine\.getGameAttribute\(\"CustomLists\"\)\.h\.JewelDesc\[e-100\|0\]\[12\]\)"
MULTIPLIED = re.compile(rf"{VALUE}\*p\._customBlock_MainframeBonus\((\d+)\)")
EXEMPT = re.compile(rf"(\d+)==e\?{VALUE}:")


def read_jewel_rules(root: Node, source: bytes) -> Record:
    """``{"node": n, "exempt": [jewel, ...]}``.

    Raises:
        FactNotFound: If the jewels are multiplied by other than one node.
    """
    text = source.decode("utf-8", "replace")
    nodes = set(MULTIPLIED.findall(text))
    if len(nodes) != 1:
        raise FactNotFound(f"the jewels are multiplied by {len(nodes)} different nodes, not one")
    return {"node": int(nodes.pop()), "exempt": sorted({int(one) - 100 for one in EXEMPT.findall(text)})}


JEWEL_RULES = Fact(
    name="jewel_rules",
    at=WHOLE_FILE,
    about="which mainframe node multiplies the Laboratory's jewels, and which jewels it skips",
    read=read_jewel_rules,
    gives=JewelRules,
    publish=OneRow("jewels", category="Worlds/4"),
)
