"""How many jar collectibles the first page holds, from the jar's collectible roll.

When a jar gives a new collectible, the game picks one the player does not
have, from the first page's collectibles alone until the second panel is
unlocked (``JarExtraUI`` 2)::

    if (1 == Holes("JarExtraUI", 2, 0)) for (i = 0; 40 > i;) ... else for (i = 0; 16 > i;) ...

and the collectibles screen draws ``16 > i`` on the first panel, the rest on
the second. The record: ``{"first": 16, "all": 40}``.
"""

from __future__ import annotations

import re

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The new-collectible roll: every collectible with the second panel, else the first page's.
ROLL = re.compile(r'"JarExtraUI",2,0\)\)for\(i=0;(\d+)>i;\)s=i\+\+,0==\w+\.engine\.getGameAttribute\("Holes"\)\[24\]\[s\]'
                  r'&&this\._DL1\.push\(s\);else for\(i=0;(\d+)>i;\)')


def _read(code: str) -> Record:
    found = {(int(match.group(1)), int(match.group(2))) for match in ROLL.finditer(code)}
    if len(found) != 1:
        raise FactNotFound(f"the jar collectible roll: {sorted(found)} in the known shape")
    every, first = found.pop()
    return {"first": first, "all": every}


def read_jar_collectible_pages(root: Node, source: bytes) -> Record:
    """``{"first": n, "all": n}``: the first page's collectibles and all of them.

    Raises:
        FactNotFound: If the roll is not in the shape above.
    """
    return _read(text_of(root, source))


class JarCollectiblePagesRecord(Model):
    """The ``jar_collectible_pages`` record."""

    first: int
    all_: int = Field(alias='all')


JAR_COLLECTIBLE_PAGES = Fact(
    name="jar_collectible_pages",
    at=WHOLE_FILE,
    about="how many jar collectibles the first page holds, before the second panel is unlocked",
    read=read_jar_collectible_pages,
    gives=JarCollectiblePagesRecord,
)
