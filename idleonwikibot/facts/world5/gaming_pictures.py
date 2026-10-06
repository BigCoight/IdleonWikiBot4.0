"""Which picture the Gaming screen draws for the Elegant Seashell, by its rank.

The import screen draws the seashell as::

    addImgInst("GamingItem3_" + Math.min(15, Math.min(9, rank) + Math.floor(Math.max(0, (rank - 9) / 5))) + ".png")

so each rank below ``singles`` has its own picture, every ``every`` ranks after
share one, and no picture past ``cap`` is drawn.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The seashell's rank as the screen reads it.
RANK = r'\w+\.asNumber\(\w+\.engine\.getGameAttribute\("GamingSprout"\)\[28\]\[2\]\)'
PICTURE = re.compile(
    r'"GamingItem3_"\+Math\.min\((\d+),Math\.min\((\d+),' + RANK + r'\)\+Math\.floor\(Math\.max\(0,\(' + RANK +
    r'-(\d+)\)/(\d+)\)\)\)\+"\.png"'
)


def read_seashell_pictures(root: Node, source: bytes) -> Record:
    """``{"cap", "singles", "every"}``: the picture is ``min(cap, min(singles, rank) + floor(max(0, rank - singles) / every))``.

    Raises:
        FactNotFound: If the picture is not chosen one way, or its two thresholds differ.
    """
    found = set(PICTURE.findall(source.decode("utf-8", "replace")))
    if len(found) != 1:
        raise FactNotFound(f"the seashell's picture is chosen {len(found)} ways, not one")
    cap, singles, past, every = (int(one) for one in found.pop())
    if singles != past:
        raise FactNotFound(f"the seashell's single pictures end at {singles} and the shared ones start past {past}")
    return {"cap": cap, "singles": singles, "every": every}


class SeashellPicturesRecord(Model):
    """The ``seashell_pictures`` record."""

    cap: int
    singles: int
    every: int


SEASHELL_PICTURES = Fact(
    name="seashell_pictures",
    at=WHOLE_FILE,
    about="which picture the Elegant Seashell is drawn with at each rank",
    read=read_seashell_pictures,
    gives=SeashellPicturesRecord,
)
