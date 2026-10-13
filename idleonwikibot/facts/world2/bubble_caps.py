"""The most an alchemy bubble's bonus counts for where the game uses it.

A bubble's total is read as ``DNSM.AlchBubbles.h.<key>``; some of its readers
cap it on the spot:

- ``Math.min(N, <key>)``: at most ``N``;
- ``Math.min(N, <key> / 100)``: at most ``100 N``;
- ``Math.max(M, 1 - <key> / 100)`` and ``Math.max(M, 1 - (<other> + <key>) / 100)``:
  a reduction of at most ``100 (1 - M)``, shared with the other terms where
  there are some (``AlchVials.h.AlchBubbleCost``: a vial).

Each reader is one record; a bubble read in several places has several.
"""

from __future__ import annotations

import re
from collections.abc import Iterator

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

READ = re.compile(r'^(?:c\.asNumber\()?a\.engine\.getGameAttribute\("DNSM"\)\.h\.(AlchBubbles|AlchVials)\.h\.(\w+)\)?$')
NUMBER = re.compile(r"^-?(?:\d+(?:\.\d+)?|\.\d+)$")


def read_bubble_caps(root: Node, source: bytes) -> Record:
    """Each capped read: the bubble's key, the cap in the bubble's own units, and what shares it.

    Raises:
        FactNotFound: If no bubble's read is capped.
    """
    found: list[Record] = []
    for node in _all(root, "member_expression"):
        said = text_of(node, source)
        read = READ.match(said)
        if read is None or read.group(1) != "AlchBubbles":
            continue
        cap = _cap(node, source)
        if cap is not None and cap not in found:
            found.append({"key": read.group(2), **cap})
    found = [dict(one) for one in {tuple(sorted((k, str(v)) for k, v in one.items())): one for one in found}.values()]
    if not found:
        raise FactNotFound("no alchemy bubble's read is capped")
    return {"caps": found}


def _cap(node: Node, source: bytes) -> Record | None:
    """The ``Math.min`` or ``Math.max`` around the read, as the bubble's cap."""
    inner: Node = node
    while inner.parent is not None and inner.parent.type in ("parenthesized_expression", "binary_expression",
                                                             "arguments", "call_expression"):
        parent = inner.parent
        if parent.type == "call_expression":
            name = text_of(parent.child_by_field_name("function") or parent, source)
            if name == "c.asNumber":
                inner = parent
                continue
            arguments = parent.child_by_field_name("arguments")
            if name in ("Math.min", "Math.max") and arguments is not None and len(arguments.named_children) == 2:
                bound, value = arguments.named_children
                if not NUMBER.match(text_of(bound, source)):
                    return None
                return _shaped(name, float(text_of(bound, source)), unwrapped(value), source)
            return None
        inner = parent
    return None


def _shaped(name: str, bound: float, value: Node, source: bytes) -> Record | None:
    said = re.sub(r"\s+", "", text_of(value, source))
    said = re.sub(r'c\.asNumber\(a\.engine\.getGameAttribute\("DNSM"\)\.h\.(\w+)\.h\.(\w+)\)', r"\1.\2", said)
    said = re.sub(r'a\.engine\.getGameAttribute\("DNSM"\)\.h\.(\w+)\.h\.(\w+)', r"\1.\2", said)
    said = re.sub(r"^\((.*)\)$", r"\1", said)
    if name == "Math.min":
        if re.fullmatch(r"\(?AlchBubbles\.\w+\)?", said):
            return {"most": _number(bound)}
        if re.fullmatch(r"\(?AlchBubbles\.\w+\)?/100", said):
            return {"most": _number(100 * bound)}
        return None
    reduced = re.fullmatch(r"1-\(?(.+?)\)?/100", said)
    if reduced is None:
        return None
    terms = [one.strip("()") for one in reduced.group(1).split("+")]
    others = [one for one in terms if not one.startswith("AlchBubbles.")]
    if len(others) == len(terms):
        return None
    return {"most": _number(100 * (1 - bound)), "sharedWith": others}


def _number(value: float) -> float | int:
    value = round(value, 6)
    return int(value) if value == int(value) else value


def _all(root: Node, kind: str) -> Iterator[Node]:
    stack = [root]
    while stack:
        node = stack.pop()
        if node.type == kind:
            yield node
        stack.extend(reversed(node.children))


class BubbleCapsRecord(Model):
    """The ``bubble_caps`` record: each capped read."""

    #: Each read: ``key``, ``most`` (in the bubble's units), and ``sharedWith`` (the terms sharing a reduction).
    caps: list[dict[str, object]]


#: The most an alchemy bubble's bonus counts for where the game uses it.
BUBBLE_CAPS = Fact(
    name="bubble_caps",
    at=WHOLE_FILE,
    about="the most an alchemy bubble's bonus counts for where the game uses it",
    read=read_bubble_caps,
    gives=BubbleCapsRecord,
)
