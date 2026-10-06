"""How a collected cog rolls its boost, per cog tier, from the cog reward handler.

Each tier's branch, ``if (N == this._dummynumber)``, gives a cog a boost with
one draw and then picks its boost area and its boosted stat from trees of
draws::

    DummyText = "none", .25 > random() && (
        .8 > random() ? (.5 > random() ? h = "adjacent" : h = "diagonal")
                      : (.25 > random() ? h = "up" : ...),
        .7 > random() ? e = randomInt(8, 15) : g = randomInt(8, 15))

A tree is ``p > random() ? <left> : <right>``, its leaves an assignment of an
area to ``h`` or of a stat (by its ``CogMapKeys`` letter) to a ``randomInt(a, b)``.
The record holds, per tier from Nooby, the boost's chance, each area's and each
stat's chance given a boost, and each stat's range; the tiers' names are the
game's, from its cog naming (``"Nooby_"``, ``"Decent_"``, ...). ``areaNames``
names each area as the cog naming does: the roll marks an area with a two-letter
code (``"ad"``, ``"co"``; an ``up`` area is its own mark) and the naming writes
``"ad" -> "Adjay_Cog"``, the last area of its chain taking the last name.
"""

from __future__ import annotations

import re
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: A tier's branch, from its number to the start of its boost.
TIER = re.compile(r'(\d)==this\._dummynumber\)this\._dummynumber=this\._dummynumber3,this\._DummyText="none",(\d*\.?\d+)>\w+\.randomFloat\(\)&&\(')
DRAW = re.compile(r"(\d*\.?\d+)>\w+\.randomFloat\(\)\?")
AREA = re.compile(r'\.h\.h="(\w+)"')
STAT = re.compile(r"randomInt\((\d+),(\d+)\)[^?:]*?\.h\.(\w)=")
#: The cog tiers' names, as the cog naming writes each by its tier digit.
NAMES = re.compile(r'"(\d)"==\w+\.charAt\(3\)\?\w+\.engine\.getGameAttribute\("DNSM"\)\.h\.KTMdznn3="(\w+?)_"')
#: The roll's mark for an area: the code it writes, or the area itself.
MARK = re.compile(r'_DummyText="(\w\w)"')
#: The cog naming: an area's code and its name; the chain ends in a name with no code.
AREA_NAMES = re.compile(r'"(\w\w)"==\w+\.substring\(4,6\)\?\(\w+=\w+\.engine\.getGameAttribute\("DNSM"\),\w+=\w+\.string\(\w+\.engine\.getGameAttribute\("DNSM"\)\.h\.KTMdznn3\)\+"(\w+?)_Cog"\)')
LAST_NAME = re.compile(r'"ro"==\w+\.substring\(4,6\)\?\(.{0,200}?_Cog"\):\(.{0,200}?\+"(\w+?)_Cog"\)')


def _leaf(text: str, at: int) -> tuple[str, int]:
    """The text of one leaf from ``at``: up to a ``:``, ``,`` or unmatched ``)`` outside brackets."""
    depth, i = 0, at
    while i < len(text):
        char = text[i]
        if char in "([":
            depth += 1
        elif char in ")]":
            if depth == 0:
                break
            depth -= 1
        elif char in ":," and depth == 0:
            break
        elif char == '"':
            i = text.index('"', i + 1)
        i += 1
    return text[at:i], i


def _tree(text: str, at: int) -> tuple[Any, int]:
    """A draw tree from ``at``: ``("?", p, left, right)`` or the leaf's text."""
    found = DRAW.match(text, at)
    if found is None:
        return _leaf(text, at)
    left, after = _tree(text, found.end())
    if text[after] != ":":
        raise FactNotFound(f"a cog draw at {at} has no ':'")
    right, end = _tree(text, after + 1)
    return ("?", float(found.group(1)), left, right), end


def _chances(tree: Any, weight: float, out: dict[str, float], read: Any) -> None:
    if isinstance(tree, tuple):
        _, p, left, right = tree
        _chances(left, weight * p, out, read)
        _chances(right, weight * (1 - p), out, read)
        return
    key = read(tree)
    out[key] = out.get(key, 0) + weight


def _area(leaf: str, marks: dict[str, str] | None = None) -> str:
    found = AREA.search(leaf)
    if found is None:
        raise FactNotFound(f"a boost area leaf names no area: {leaf[:80]}")
    if marks is not None:
        mark = MARK.search(leaf)
        marks[found.group(1)] = mark.group(1) if mark else found.group(1)
    return found.group(1)


def read_boost_cog_roll(root: Node, source: bytes) -> Record:
    """``{"tiers": [{"name", "boostChance", "areas", "stats", "ranges"}], "areaNames": {area: name}}``.

    Raises:
        FactNotFound: If a tier's branch is not found once, or a tree does not read.
    """
    text = source.decode("utf-8", "replace")
    names = dict(NAMES.findall(text))
    coded = dict(AREA_NAMES.findall(text))
    last = LAST_NAME.search(text)
    if not coded or last is None:
        raise FactNotFound("the cog naming's area names are not found")
    marks: dict[str, str] = {}
    tiers = []
    for number in range(4):
        found = [m for m in TIER.finditer(text) if m.group(1) == str(number)]
        if len(found) != 1:
            raise FactNotFound(f"cog tier {number}'s boost is written {len(found)} times, not once")
        start = found[0].end()
        areas_tree, after = _tree(text, start)
        if text[after] != ",":
            raise FactNotFound(f"cog tier {number}: no stat after the area")
        rest, _ = _leaf(text, after + 1)
        # The stat is a tree of draws, or one assignment run (`i=...,n=randomInt(5,10),i.h.e=n`).
        stat_tree = _tree(text, after + 1)[0] if DRAW.match(text, after + 1) else text[after + 1 : text.index(")", text.index("randomInt", after)) + 40]
        areas: dict[str, float] = {}
        _chances(areas_tree, 1.0, areas, lambda leaf: _area(leaf, marks))
        stats: dict[str, float] = {}
        ranges: dict[str, list[int]] = {}

        def stat(leaf: str, ranges: dict[str, list[int]] = ranges) -> str:
            hit = STAT.search(leaf)
            if hit is None:
                raise FactNotFound(f"a boost stat leaf rolls no stat: {leaf[:80]}")
            ranges[hit.group(3)] = [int(hit.group(1)), int(hit.group(2))]
            return hit.group(3)

        _chances(stat_tree, 1.0, stats, stat)
        del rest
        tiers.append({
            "name": names.get(str(number), str(number)), "boostChance": float(found[0].group(2)),
            "areas": areas, "stats": stats, "ranges": ranges,
        })
    fallback = str(last.group(1))
    area_names = {area: str(coded.get(mark, coded.get(area, fallback))).replace("_", " ") for area, mark in marks.items()}
    return {"tiers": tiers, "areaNames": area_names}


class Tier(Model):
    """One tier: its chance to boost, and the chances of each area and stat, with
    each stat's range, by letter."""

    name: str
    boost_chance: float
    areas: dict[str, float]
    stats: dict[str, float]
    ranges: dict[str, list[int]]


class BoostCogRollRecord(Model):
    """The ``boost_cog_roll`` record: the tiers, and each area's name."""

    tiers: list[Tier]
    area_names: dict[str, str]


BOOST_COG_ROLL = Fact(
    name="boost_cog_roll",
    at=WHOLE_FILE,
    about="the chance a collected cog of each tier gets a boost, and the boost's areas, stats and ranges",
    read=read_boost_cog_roll,
    gives=BoostCogRollRecord,
)
