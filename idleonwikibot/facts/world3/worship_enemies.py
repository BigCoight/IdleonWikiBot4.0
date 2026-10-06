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

import re

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

SIZES = re.compile(r"this\._DummyList\.push\(\"Null\"\),((?:this\._DummyList\.push\(\"\w+\"\),)+)this\._GenINFO\.push\(this\._DummyList\)")
NAME = re.compile(r"push\(\"(\w+)\"\)")
SKULL = re.compile(r"\"StatusSkull\"\+Math\.min\(c\.asNumber\(this\._DummyList\[1\]\),(\d+)\)")
TOWER = re.compile(r"h\.TowerInfo\[(\d+)\+c\.asNumber\(this\._DummyList\[0\]\)\|0\]\[0\]")
SOUL = re.compile(r"DropSomething\(\"(\w+)\"\+Math\.round\((\d+)\+p\._customBlock_WorshipStuff\(\"TrialType\"")


def _once(pattern: re.Pattern[str], text: str, what: str) -> tuple[str, ...]:
    found = set(pattern.findall(text))
    if len(found) != 1:
        raise FactNotFound(f"Worship's {what} is written {len(found)} ways, not one")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_worship_enemies(root: Node, source: bytes) -> Record:
    """``{"sizes": [name, ...], "skullCap": n, "soul": {"prefix", "from"}, "towerFrom": n}``.

    ``sizes`` holds sizes 1 and up, in order.

    Raises:
        FactNotFound: If the size list, the skull cap, the soul drop or the
            towers' first building is not found once.
    """
    text = source.decode("utf-8", "replace")
    (sizes,) = _once(SIZES, text, "size list")
    (cap,) = _once(SKULL, text, "skull cap")
    prefix, start = _once(SOUL, text, "soul drop")
    (tower_from,) = _once(TOWER, text, "tower names")
    return {"sizes": NAME.findall(sizes), "skullCap": int(cap), "soul": {"prefix": prefix, "from": int(start)},
            "towerFrom": int(tower_from)}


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
    read=read_worship_enemies,
    gives=WorshipEnemiesRecord,
)
