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

from typing import Any

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import strings_equal_to, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.pushed import pushes_from
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model


def read_sizes(root: Node, source: bytes) -> Record:
    """``{"sizes": [...]}``: the names pushed after ``"Null"``, sizes 1 and up.

    Raises:
        FactNotFound: If the list is not built once.
    """
    runs = set()
    for null in strings_equal_to(root, "Null"):
        arguments = null.parent
        call = arguments.parent if arguments is not None and arguments.type == "arguments" else None
        callee = call.child_by_field_name("function") if call is not None and call.type == "call_expression" else None
        if call is None or callee is None or text_of(callee, source) != "this._DummyList.push":
            continue
        try:
            pushed = pushes_from(call, source)
        except FactNotFound:
            continue
        if len(pushed) > 1 and all(isinstance(one, str) and one.replace("_", "").isalnum() for one in pushed):
            runs.add(tuple(str(one) for one in pushed[1:]))
    if len(runs) != 1:
        raise FactNotFound(f"Worship's size list is written {len(runs)} ways, not one")
    return {"sizes": list(runs.pop())}


def _record(parts: dict[str, Any]) -> Record:
    """``{"sizes": [name, ...], "skullCap": n, "soul": {"prefix", "from"}, "towerFrom": n}``."""
    soul = parts["soul"]
    return {
        "sizes": parts["sizes"]["sizes"], "skullCap": parts["skull"]["cap"],
        "soul": {"prefix": soul["prefix"], "from": soul["from"]}, "towerFrom": parts["tower"]["from"],
    }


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
            "sizes": read_sizes,
            "skull": Pieces(
                (Same('"StatusSkull" + min(this._DummyList[1], $cap)'),),
                holes={"cap": Int(1, 999)}, anchor=Literal("StatusSkull"),
            ),
            "soul": Pieces(
                (Same('DropSomething($prefix + round(WorshipStuff("TrialType", $$$) + $from), $$$)'),),
                holes={"prefix": Text(), "from": Int(0, 99)}, anchor=Literal("TrialType"),
            ),
            "tower": Pieces(
                (Same("CustomLists.h.TowerInfo[this._DummyList[0] + $from][0]"),),
                holes={"from": Int(0, 999)}, anchor=Name("TowerInfo"),
            ),
        },
        record=_record,
    ),
    gives=WorshipEnemiesRecord,
)
