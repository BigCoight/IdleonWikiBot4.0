"""Holes for code the game caps: a capped expression that reads a bonus, and a cap other bonuses raise."""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.core.logic.rule_math import MATH
from idleonwikibot.facts.shapes.holes import HoleRefused, Raw

#: The game's totals table, read as ``DNSM.h.<table>.h.<key>``.
TOTALS = "DNSM.h."


def _written(node: Canon) -> bool:
    return node.kind in {"num", "str"}


def reads_bonus(node: Canon) -> bool:
    """Whether ``node`` reads a value by a key the code writes out: a block called with a number or a
    text (``Companions(45)``), an entry of the totals table (``DNSM.h.AlchBubbles.h.Y4``) or of a
    save list (``Tasks[2][3][6]``)."""
    if node.kind == "call":
        return node.label not in MATH and any(map(_written, node.children))
    if node.kind == "index":
        held = node.children[0]
        return _written(node.children[1]) and (held.kind in {"attr", "index"} or text(held).startswith(TOTALS))
    return node.kind == "member" and node.label != "h" and text(node).startswith(TOTALS) and text(node).count(".h.") > 1


def _rule(node: Canon, source: bytes) -> Json:
    if not any(map(reads_bonus, node.walk())):
        raise HoleRefused(f"`{text(node)[:60]}` reads nothing by a written key")
    return Raw(inputs=True).read_from(node, source)


@dataclass(frozen=True, slots=True)
class Reading:
    """Code that reads a value by a key it writes out (:func:`reads_bonus`), read as a rule as the
    bundle writes it (:class:`~facts.shapes.holes.Raw` with ``inputs``)."""

    def read(self, node: Canon) -> Json:
        raise HoleRefused("a reading hole needs the bundle it was matched in")

    def read_from(self, node: Canon, source: bytes) -> Json:
        return _rule(node, source)

    def describe(self) -> str:
        return "code reading a value by a written key"


@dataclass(frozen=True, slots=True)
class Raised:
    """A cap other bonuses raise, read as :class:`Reading` is: a number with what adds to it
    (``90 + 5 * MainframeBonus(108)``), or the least of several."""

    def _raised(self, node: Canon) -> bool:
        if node.kind == "call" and node.label == "min":
            return all(map(self._raised, node.children))
        return node.kind == "binary" and node.label == "+" and any(one.kind == "num" for one in node.children)

    def read(self, node: Canon) -> Json:
        raise HoleRefused("a raised hole needs the bundle it was matched in")

    def read_from(self, node: Canon, source: bytes) -> Json:
        if not self._raised(node):
            raise HoleRefused(f"`{text(node)[:60]}` is no number something adds to")
        return _rule(node, source)

    def describe(self) -> str:
        return "a cap other bonuses raise"
