"""Where in a canonical tree a pattern could match, from the names the pattern cannot do without.

Trying a pattern on every node of a whole bundle costs a minute a fact. A match holds every name, number and
operator the pattern writes, so only a node holding all of them is tried: the index lists each label's places
in the tree's own order, and a node holds a label where one of its places falls in the node's stretch of it.

**A node is passed over only where a match is impossible.** What a pattern may be matched without -- a hole, a
minifier's local, a block or a sum of one term, which the code writes in more than one way -- is not required.
"""

from __future__ import annotations

from array import array
from bisect import bisect_left
from collections.abc import Iterator

from idleonwikibot.core.extract.facts import Memo
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.pattern import is_hole, is_pattern_local, lone_term

#: Kinds the code writes in more than one way for one pattern, so their own labels are not required.
_LOOSE = frozenset({"block", "seq", "empty"})


def required(p: Canon) -> frozenset[str]:
    """The labels every match of ``p`` holds somewhere in it."""
    if is_hole(p) or (p.kind == "name" and is_pattern_local(p.label)):
        return frozenset()
    own: set[str] = {p.label} if p.label and p.kind not in _LOOSE and lone_term(p) is None else set()
    return frozenset[str]().union(own, *(required(one) for one in p.children))


class CandidateIndex:
    """One canonical tree in walk order, with each label's places in it."""

    def __init__(self, tree: Canon) -> None:
        self.nodes: list[Canon] = []
        #: Each node's parent, by place; the root's is -1.
        self.parents = array("i")
        #: The place after each node's last descendant.
        self.ends = array("i")
        self.places: dict[str, array[int]] = {}
        self._build(tree)

    def _build(self, tree: Canon) -> None:
        nodes, parents, places = self.nodes, self.parents, self.places
        stack: list[tuple[Canon, int]] = [(tree, -1)]
        while stack:
            one, parent = stack.pop()
            at = len(nodes)
            nodes.append(one)
            parents.append(parent)
            held = places.get(one.label)
            if held is None:
                held = places[one.label] = array("i")
            held.append(at)
            stack.extend((child, at) for child in reversed(one.children))
        self.ends = array("i", range(1, len(nodes) + 1))
        for at in range(len(nodes) - 1, 0, -1):
            parent = parents[at]
            if self.ends[at] > self.ends[parent]:
                self.ends[parent] = self.ends[at]

    def holding(self, labels: frozenset[str]) -> Iterator[int]:
        """The place of each node holding every one of ``labels``, in walk order."""
        if not labels:
            yield from range(len(self.nodes))
            return
        listed = sorted((self.places.get(one, array("i")) for one in labels), key=len)
        rarest, others = listed[0], listed[1:]
        above: set[int] = set()
        for at in rarest:
            while at != -1 and at not in above:
                above.add(at)
                at = self.parents[at]
        for at in sorted(above):
            if all(self._has(one, at) for one in others):
                yield at

    def _has(self, places: array[int], at: int) -> bool:
        first = bisect_left(places, at)
        return first < len(places) and places[first] < self.ends[at]

    def operand_of(self, at: int, kind: str, label: str) -> bool:
        """Whether the node at ``at`` is an operand of a ``kind`` written ``label``."""
        parent = self.parents[at]
        return parent != -1 and self.nodes[parent].kind == kind and self.nodes[parent].label == label


#: Each canonical tree's index, by the tree itself.
_INDEXES: Memo[tuple[Canon, CandidateIndex]] = Memo()


def index_of(tree: Canon) -> CandidateIndex:
    """``tree``'s index, built once per facts pass."""
    # The tree is kept with its index: its id names it only while it is held.
    return _INDEXES.remembered(("candidates", id(tree)), lambda: (tree, CandidateIndex(tree)))[1]
