"""The Time Candy a talent drops on an AFK claim, from the away-time branch.

    0 == (s = t++) && e._AwayTime / 3600 >= 29.8 && GetTalentNumber(1, 633) > random.randomFloatBetween(0, 100)
        && (... 150 <= hours ? (DummyNumber = 4, chance && DummyNumber += 1)
             : 100 <= hours ? (DummyNumber = 3, ...) : 60 <= hours ? (DummyNumber = 2, ...)
             : (DummyNumber = 1, ...), DummyText = "Timecandy" + DummyNumber)

A claim of at least ``hours`` rolls the talent's percent; the candy is the
band's level, or one more on a second roll, so ``Timecandy`` + the lowest
level to + the highest level plus one. The chances move with the hours away
and are not recorded.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models._core.base import Model


class AwayCandyTalentRecord(Model):
    """The ``away_candy_talent`` record: the talent, the claim's least hours, and the candies it can give."""

    talent: int
    hours: float
    items: list[str]


_BRANCH = Pieces(
    anchor=Name("TC40p"),
    pieces=(
        "$_ && $_._AwayTime / 3600 >= $hours && GetTalentNumber(1, $talent) > random.randomFloatBetween(0, 100)",
        Each("DummyNumber = $level"),
        "DummyText = $prefix + DummyNumber",
    ),
    holes={"hours": Number(0, 1e4), "talent": Int(0, 10000), "level": Int(1, 20), "prefix": Text()},
)


def read_away_candy_talent(root: Node, source: bytes) -> Record:
    """The candies from the lowest band's level to one past the highest.

    Raises:
        FactNotFound: If the bands' levels are not a run from 1.
    """
    parts = _BRANCH(root, source)
    levels = sorted(parts["level"])
    if levels != list(range(1, len(levels) + 1)):
        raise FactNotFound(f"away candy talent: the bands set levels {levels}, not a run from 1")
    items = [f"{parts['prefix']}{level}" for level in [*levels, levels[-1] + 1]]
    return {"talent": parts["talent"], "hours": parts["hours"], "items": items}


AWAY_CANDY_TALENT = Fact(
    name="away_candy_talent",
    at=WHOLE_FILE,
    about="the Time Candy a talent drops on an AFK claim",
    read=read_away_candy_talent,
    gives=AwayCandyTalentRecord,
)
