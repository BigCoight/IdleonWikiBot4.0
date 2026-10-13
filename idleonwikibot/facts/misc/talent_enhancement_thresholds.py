"""The bonus of the enhancing talent at which each talent's enhancement turns on.

``TalentEnh(-1)`` builds the enhanced talents' map, one test a talent::

    25 <= getbonus2(1, 49, -1) && (DNSM.TalENHNC.h[42] = 1)
    250 <= getbonus2(1, 49, -1) && 0 < GetTalentNumber(1, 35) && (...)

``getbonus2(1, 49, -1)`` is talent 49's first bonus, the best across the
account's characters. The record: each talent, its threshold and the
enhancing talent. A test enabling no ``TalENHNC`` entry names its talent by
the ``GetTalentNumber(1, t)`` beside it.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.guards import conjoined, valued
from idleonwikibot.models.base import Model

THRESHOLD = re.compile(r"^(\d+)<=\w+\._customBlock_getbonus2\(1,(\d+),-1\)$")
ENHANCED = re.compile(r"\w+\.h\[(\d+)\]=")
OWNS = re.compile(r"^0<\w+\._customBlock_GetTalentNumber\(1,(\d+)\)$")
FUNCTION = "_customBlock_TalentEnh"


def read_talent_enhancement_thresholds(root: Node, source: bytes) -> Record:
    """Each enhanced talent, the enhancing talent's bonus it needs, and the enhancing talent.

    Raises:
        FactNotFound: If the enhancement function or its tests are not found.
    """
    body = _function(root, source)
    found: list[Record] = []
    stack = [body]
    while stack:
        node = stack.pop()
        stack.extend(reversed(node.children))
        if node.type != "binary_expression" or text_of(node.child_by_field_name("operator") or node, source) != "&&":
            continue
        if node.parent is not None and node.parent.type == "binary_expression":
            continue
        parts = [re.sub(r"\s+", "", text_of(one, source)) for one in conjoined(valued(node), source)]
        test = THRESHOLD.match(parts[0]) if parts else None
        if test is None:
            continue
        # The map is written straight (``TalENHNC.h[42] = 1``) or through a temporary holding it
        # (``t = TalENHNC, t.h[79] = ...``): an entry counts where the chain names the map.
        rest = "".join(parts[1:])
        talents = ENHANCED.findall(rest) if "TalENHNC" in rest else []
        owned = [m.group(1) for part in parts[1:] if (m := OWNS.match(part))]
        talent = talents[0] if talents else (owned[0] if owned else None)
        if talent is None:
            continue
        found.append({"talent": int(talent), "at": int(test.group(1)), "by": int(test.group(2))})
    if not found:
        raise FactNotFound(f"{FUNCTION} tests no talent's enhancement")
    return {"thresholds": found}


def _function(root: Node, source: bytes) -> Node:
    stack = [root]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            if left is not None and right is not None and text_of(left, source).endswith("." + FUNCTION):
                return right
        stack.extend(node.children)
    raise FactNotFound(f"{FUNCTION} is not defined")


class TalentEnhancementThresholdsRecord(Model):
    """The ``talent_enhancement_thresholds`` record."""

    thresholds: list[dict[str, int]]


#: The bonus of the enhancing talent at which each enhancement turns on.
TALENT_ENHANCEMENT_THRESHOLDS = Fact(
    name="talent_enhancement_thresholds",
    at=WHOLE_FILE,
    about="the bonus of the enhancing talent at which each talent's enhancement turns on",
    read=read_talent_enhancement_thresholds,
    gives=TalentEnhancementThresholdsRecord,
)
