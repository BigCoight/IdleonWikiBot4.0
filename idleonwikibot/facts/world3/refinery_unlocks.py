"""What each refinery salt costs to unlock, from the refinery screen's own list.

The screen's ``init`` pushes the list, after its two ``"Blank"`` slots::

    this._DummyList=[], this._DummyList.push(0), this._DummyList.push(0),
    this._DummyList.push(40), ..., this._GenINFO.push(this._DummyList)

and unlocks salt ``s`` (from 0) for ``list[s + 1]`` of the salt before it,
taken from storage. The first salt is open from the start.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

LIST = re.compile(
    r'_DummyList\.push\("Blank"\),this\._DummyList\.push\("Blank"\),this\._GenINFO\.push\(this\._DummyList\),'
    r"this\._DummyList=\[\],((?:this\._DummyList\.push\(\d*\.?\d+(?:e\d+)?\),)+)this\._GenINFO\.push\(this\._DummyList\)"
)
#: Where the screen reads a salt's cost: the list entry one past the salt.
READ = re.compile(r'"Refinery"\+Math\.round\(\w+\+3\*\w+\.asNumber\(this\._GenINFO\[35\]\)\),\w+\.asNumber\(\w+\.h\[\w+\]\)>=\w+\.asNumber\(this\._GenINFO\[(\d+)\]\[1\+')


def read_refinery_unlocks(root: Node, source: bytes) -> Record:
    """``{"costs": [salt 0's, salt 1's, ...]}``, each in the salt before it; 0 for the first.

    Raises:
        FactNotFound: If the list is not written once.
    """
    text = source.decode("utf-8", "replace")
    found = {m.group(1) for m in LIST.finditer(text)}
    if len(found) != 1:
        raise FactNotFound(f"the refinery unlock list is written {len(found)} ways, not one")
    if not READ.search(text):
        raise FactNotFound("the refinery screen no longer reads a salt's cost one past the salt")
    values = [float(value) for value in re.findall(r"push\(([^)]*)\)", found.pop())]
    return {"costs": [int(value) for value in values[1:]]}


class RefineryUnlocksRecord(Model):
    """The ``refinery_unlocks`` record."""

    costs: list[int]


REFINERY_UNLOCKS = Fact(
    name="refinery_unlocks",
    at=WHOLE_FILE,
    about="what each refinery salt costs to unlock, in the salt before it",
    read=read_refinery_unlocks,
    gives=RefineryUnlocksRecord,
)
