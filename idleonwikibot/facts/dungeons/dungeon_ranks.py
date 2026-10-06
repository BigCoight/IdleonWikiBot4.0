"""The Dungeon ranks the game ships an icon for.

The dungeon screen draws ``"Dung_Rank" + rank + ".png"``; the bundle's asset
list holds ``Dung_Rank0`` to ``Dung_Rank<most>``. Rank 0 is the blank icon of a
player with no rank, so the ranks are 1 to ``most``. No table in the game lists
them.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model


def read_dungeon_ranks(root: Node, source: bytes) -> Record:
    """``{"most": n}``: the highest rank with an icon.

    Raises:
        FactNotFound: If the screen does not draw the icon by rank, or the
            icons are not numbered from 0 without a gap.
    """
    text = text_of(root, source)
    if '"Dung_Rank"+' not in text:
        raise FactNotFound("the dungeon screen does not draw Dung_Rank by rank")
    ranks = sorted({int(one) for one in re.findall(r"assets%2Fdata%2FDung_Rank(\d+)\.png", text)})
    if not ranks or ranks != list(range(ranks[-1] + 1)):
        raise FactNotFound(f"the rank icons are not 0 to n without a gap: {ranks[:3]}...{ranks[-3:]}")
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
)
