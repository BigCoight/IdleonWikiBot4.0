"""Worship's enemy sizes, its highest skull and the soul each totem pays.

The tower-defence screen names its sizes in a list it builds once, ``"Null"``
first, so a wave's size ``n`` is the ``n``-th name::

    this._DummyList.push("Null"), this._DummyList.push("Zoomo"), ...

An enemy wears the skull ``"StatusSkull" + Math.min(rank, 16)``: ranks past the
cap share its picture. A totem's wave drops
``"Soul" + Math.round(1 + WorshipStuff("TrialType", map))``, the item its
totem's number names, from 1. The screen names tower ``t`` from building
``TowerInfo[9 + t]`` and reads its traits from ``TDtraits[t]``.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.scratch import Pushes
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class WorshipEnemiesSoul(Model):
    """``WorshipEnemiesRecord.soul``."""

    prefix: str
    from_: int = Field(alias='from')


class WorshipEnemiesRecord(Model):
    """The ``worship_enemies`` record."""

    sizes: list[str]
    skull_cap: int
    soul: WorshipEnemiesSoul
    tower_from: int


WORSHIP_ENEMIES = Fact(
    name="worship_enemies",
    at=WHOLE_FILE,
    about="Worship's enemy sizes, the highest skull an enemy wears, the soul each totem pays and its towers' buildings",
    read=Join(
        {
            "sizes": Pieces(
                (Same("this._DummyList.push($sizes)"),),
                holes={"sizes": Pushes("Null", skip=1, words=True)}, anchor=Literal("Null"),
            ),
            "skull": Pieces(
                (Same('"StatusSkull" + min(this._DummyList[1], $skullCap)'),),
                holes={"skullCap": Int()}, anchor=Literal("StatusSkull"),
            ),
            "soul": Pieces(
                (Same('DropSomething($prefix + round(WorshipStuff("TrialType", $$$) + $from), $$$)'),),
                holes={"prefix": Text(), "from": Int()}, anchor=Literal("TrialType"),
                layout={"soul": ("prefix", "from")},
            ),
            "tower": Pieces(
                (Same("CustomLists.h.TowerInfo[this._DummyList[0] + $towerFrom][0]"),),
                holes={"towerFrom": Int()}, anchor=Name("TowerInfo"),
            ),
        },
        flat=True,
    ),
    gives=WorshipEnemiesRecord,
    place=Place("Worship"),
)
