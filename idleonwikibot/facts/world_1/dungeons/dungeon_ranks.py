"""The Dungeon ranks the game ships an icon for.

The dungeon screen draws ``"Dung_Rank" + rank + ".png"``; the bundle's asset
list holds ``Dung_Rank0`` to ``Dung_Rank<most>``. Rank 0 is the blank icon of a
player with no rank, so the ranks are 1 to ``most``. No table in the game lists
them.

The icons are read from the asset manifest (:mod:`core.extract.manifest`).
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import strings_equal_to
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Memo,
    Record,
)
from idleonwikibot.core.extract.manifest import Asset, read_manifest
from idleonwikibot.core.extract.reading import log
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: A rank icon's path, around its rank.
PREFIX, SUFFIX = "assets/data/Dung_Rank", ".png"


#: The asset manifest, read once per facts pass.
_MANIFEST: Memo[list[Asset]] = Memo()

def read_dungeon_ranks(root: Node, source: bytes) -> Record:
    """``{"most": n}``: the highest rank with an icon.

    Raises:
        FactNotFound: If the screen does not draw the icon by rank, or the
            icons are not numbered from 0 without a gap.
    """
    drawn = [
        one for one in strings_equal_to(root, "Dung_Rank")
        if one.parent is not None and one.parent.type == "binary_expression"
    ]
    if not drawn:
        raise FactNotFound("the dungeon screen does not draw Dung_Rank by rank")
    assets = _MANIFEST.remembered(("manifest",), lambda: read_manifest(source))
    ranks = sorted({
        int(rank)
        for rank in (one.id.removeprefix(PREFIX).removesuffix(SUFFIX) for one in assets if one.id.startswith(PREFIX))
        if rank.isdigit()
    })
    if not ranks or ranks != list(range(ranks[-1] + 1)):
        raise FactNotFound(f"the rank icons are not 0 to n without a gap: {ranks[:3]}...{ranks[-3:]}")
    # The value is the manifest's; the trace shows it where the screen draws the icon.
    parent = drawn[0].parent
    if parent is not None:
        log(parent, ranks[-1])
    return {"most": ranks[-1]}


class DungeonRanksRecord(Model):
    """The ``dungeon_ranks`` record."""

    most: int


DUNGEON_RANKS = Fact(
    name="dungeon_ranks",
    at=WHOLE_FILE,
    about="the Dungeon ranks the game ships an icon for",
    read=read_dungeon_ranks,
    gives=DungeonRanksRecord,
    place=Place("Dungeons"),
)
