"""How many jar collectibles the first page holds, from the jar's collectible roll.

When a jar gives a new collectible, the game picks one the player does not
have, from the first page's collectibles alone until the second panel is
unlocked (``JarExtraUI`` 2)::

    if (1 == Holes("JarExtraUI", 2, 0)) for (i = 0; 40 > i;) ... else for (i = 0; 16 > i;) ...

and the collectibles screen draws ``16 > i`` on the first panel, the rest on
the second. The record: ``{"first": 16, "all": 40}``.
"""

from __future__ import annotations

from typing import Any

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model


def _record(holes: dict[str, Any]) -> Record:
    return {"first": holes["first"], "all": holes["all"]}


class JarCollectiblePagesRecord(Model):
    """The ``jar_collectible_pages`` record."""

    first: int
    all_: int = Field(alias='all')


#: Both of the jar's lists -- the collectibles not yet found and those found --
#: are rolled the same way, and must give the same two lengths.
JAR_COLLECTIBLE_PAGES = Fact(
    name="jar_collectible_pages",
    at=WHOLE_FILE,
    about="how many jar collectibles the first page holds, before the second panel is unlocked",
    read=Pieces(
        anchor=Literal("JarExtraUI"),
        pieces=(
            Same(
                'if (Holes("JarExtraUI", 2, 0) == 1) { for ($_ = 0; $all > $_; ) { $$$ } }'
                " else { for ($_ = 0; $first > $_; ) { $$$ } }"
            ),
        ),
        holes={"all": Int(1, 10_000), "first": Int(1, 10_000)},
        record=_record,
    ),
    gives=JarCollectiblePagesRecord,
)
