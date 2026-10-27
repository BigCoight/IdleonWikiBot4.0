"""The Gaming snail's rank names, read from the list the gaming screen builds.

The names are one comma-separated string the gaming screen's behaviour
(``scripts.ActorEvents_577``) pushes onto its own ``_GenINFO`` when it starts,
and read back where it draws the snail::

    this._GenINFO[132].split(",")[GamingSprout[32][1]] + "_Snail_-_Lv." + level

**The index is proved, not assumed.** ``_GenINFO`` is every actor's scratch
list; ``[132]`` names nothing until the push that fills it is found. The
reader takes the index from the drawing, then counts the behaviour's pushes to
it in the order they run (:func:`core.extract.pushed.pushed_at`).
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    holds_token,
    matches,
    text_of,
    written,
)
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.pushed import pushed_at
from idleonwikibot.models._core.base import Model

#: The gaming screen's behaviour.
GAMING = "scripts.ActorEvents_577"

#: What the drawing appends to a name.
SUFFIX = "_Snail_-_Lv."

#: What separates the names.
SEPARATOR = ","


def read_snail_ranks(root: Node, source: bytes) -> Record:
    """``{"index": n, "names": [...]}``: the names by snail level, from 0.

    Raises:
        FactNotFound: If the drawing is not found once, or the push at its
            index is not a literal string.
    """
    prototype = behaviour_prototype(root, source, GAMING)
    index = _drawn_index(prototype, source)
    pushed = pushed_at(prototype, source, index)
    if not isinstance(pushed, str):
        raise FactNotFound(f"_GenINFO[{index}] is pushed `{pushed!r}`, not the names")
    return {"index": index, "names": pushed.split(SEPARATOR)}


def _drawn_index(prototype: Node, source: bytes) -> int:
    """The ``n`` of ``this._GenINFO[n].split(",")`` beside the snail's suffix."""
    found = {
        int(parse_number(text_of(one["at"], source)))
        for one in matches(
            prototype,
            "((binary_expression left: (_) @name right: (_) @rest)) @drawn",
        )
        if written(one["name"], source, ("_GenINFO",), (".", "split")) and holds_token(one["rest"], source, "_Snail_-_Lv")
        for one in _indexes(one["name"])
    }
    if len(found) != 1:
        raise FactNotFound(f"the snail's name is drawn from {sorted(found)} of _GenINFO, not one")
    return found.pop()


def _indexes(node: Node) -> list[dict[str, Node]]:
    return matches(
        node,
        "((subscript_expression object: (member_expression object: (this)"
        ' property: (property_identifier) @list) index: (number) @at) (#eq? @list "_GenINFO"))',
    )


class SnailRanksRecord(Model):
    """The ``snail_ranks`` record."""

    index: int
    names: list[str]


SNAIL_RANKS = Fact(
    name="snail_ranks",
    at=WHOLE_FILE,
    about="the Gaming snail's name at each level",
    read=read_snail_ranks,
    gives=SnailRanksRecord,
)
