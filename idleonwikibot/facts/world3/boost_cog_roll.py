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

The draws are read on the canonical tree: a draw is ``p > random.randomFloat()
? left : right``, a leaf whatever an arm holds that is not one.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Code, Int, Number, Text
from idleonwikibot.models._core.base import Model

#: A tier's boost: one draw, then the area and the stat drawn, under the tier's test.
BOOSTS = Collect(
    "$chance > random.randomFloat() && $boost",
    holes={"chance": Number(0, 1), "boost": Code()},
    anchor=Name("_dummynumber3"),
    tests=(("this._dummynumber == $tier", {"tier": Int(0, 9)}),),
)
#: The cog naming: each tier's name by its digit, each area's name by its code, the last area's name.
NAMING = Literal("Average_Cog")
NAMES = Collect("$_.charAt(3) == $n ? DNSM.h.KTMdznn3 = $name : $_", holes={"n": Text(), "name": Text()}, anchor=NAMING)
CODED = Collect(
    "$code == $_.substring(4, 6) ? $_ = DNSM.h.KTMdznn3 + $suffix : $_",
    holes={"code": Text(), "suffix": Text()}, anchor=NAMING,
)
LAST = Collect('"ro" == $_.substring(4, 6) ? $_ : $_ = DNSM.h.KTMdznn3 + $last', holes={"last": Text()}, anchor=NAMING)


def _draw(node: Canon) -> float | None:
    """``p`` of ``p > random.randomFloat()``, or None for anything else."""
    if node.kind == "binary" and node.label == ">" and len(node.children) == 2:
        bound, drawn = node.children
        if drawn.kind == "method" and drawn.label == "randomFloat" and bound.kind == "num" and isinstance(bound.value, float):
            return bound.value
    return None


def _tree(node: Canon) -> Any:
    """A draw tree: ``("?", p, left, right)``, or the leaf's code."""
    if node.kind == "ternary" and len(node.children) == 3:
        p = _draw(node.children[0])
        if p is not None:
            return ("?", p, _tree(node.children[1]), _tree(node.children[2]))
    return node


def _chances(tree: Any, weight: float, out: dict[str, float], read: Callable[[Canon], str]) -> None:
    if isinstance(tree, tuple):
        _, p, left, right = tree
        _chances(left, weight * p, out, read)
        _chances(right, weight * (1 - p), out, read)
        return
    key = read(tree)
    out[key] = out.get(key, 0) + weight


def _assigned(leaf: Canon, label: str) -> list[Canon]:
    """The assignments in ``leaf`` to a member named ``label``, in the code's order."""
    return sorted(
        (one for one in leaf.walk() if one.kind == "assign" and one.children and one.children[0].kind == "member"
         and one.children[0].label == label),
        key=lambda one: one.start,
    )


def _area(leaf: Canon, marks: dict[str, str]) -> str:
    area = next((str(one.children[-1].value) for one in _assigned(leaf, "h") if one.children[-1].kind == "str"), None)
    if area is None:
        raise FactNotFound("a boost area leaf names no area")
    mark = next(
        (str(one.children[-1].value) for one in _assigned(leaf, "_DummyText")
         if one.children[-1].kind == "str" and len(str(one.children[-1].value)) == 2),
        None,
    )
    marks[area] = mark or area
    return area


def _stat(leaf: Canon, ranges: dict[str, list[int]]) -> str:
    for one in sorted(leaf.walk(), key=lambda one: one.start):
        if one.kind != "assign" or len(one.children) != 2:
            continue
        target, given = one.children
        if target.kind != "member" or len(target.label) != 1 or given.kind != "method" or given.label != "randomInt":
            continue
        low, high = given.children[-2:] if len(given.children) >= 2 else (None, None)
        if low is not None and high is not None and low.kind == "num" and high.kind == "num":
            ranges[target.label] = [int(low.value or 0), int(high.value or 0)]
            return target.label
    raise FactNotFound("a boost stat leaf rolls no stat")


def _rolls_a_stat(node: Canon) -> bool:
    try:
        _stat(node, {})
    except FactNotFound:
        return False
    return True


def _boost(boost: Canon, marks: dict[str, str]) -> tuple[dict[str, float], dict[str, float], dict[str, list[int]]]:
    items = list(boost.children) if boost.kind == "seq" else [boost]
    areas: dict[str, float] = {}
    _chances(_tree(items[0]), 1.0, areas, lambda leaf: _area(leaf, marks))
    if len(items) < 2:
        raise FactNotFound("a cog boost draws no stat after its area")
    stats: dict[str, float] = {}
    ranges: dict[str, list[int]] = {}
    drawn = _tree(items[1])
    if isinstance(drawn, tuple):
        _chances(drawn, 1.0, stats, lambda leaf: _stat(leaf, ranges))
    else:
        rolled = next((one for one in items[1:] if _rolls_a_stat(one)), None)
        if rolled is None:
            raise FactNotFound("a cog boost rolls no stat")
        stats[_stat(rolled, ranges)] = 1.0
    return areas, stats, ranges


def read_boost_cog_roll(root: Node, source: bytes) -> Record:
    """``{"tiers": [{"name", "boostChance", "areas", "stats", "ranges"}], "areaNames": {area: name}}``.

    Raises:
        FactNotFound: If a tier's boost is not found once, or a tree does not read.
    """
    names = {one.found.values["n"]: one.found.values["name"] for one in NAMES.entries(root, source)}
    coded = {one.found.values["code"]: one.found.values["suffix"] for one in CODED.entries(root, source)}
    last = [one.found.values for one in LAST.entries(root, source)]
    if not coded or not last:
        raise FactNotFound("the cog naming's area names are not found")
    boosts = BOOSTS.entries(root, source)
    marks: dict[str, str] = {}
    tiers = []
    for number in range(4):
        found = [one.found for one in boosts if one.found.values["tier"] == number]
        outer = [one for one in found if not any(
            other is not one and other.node.start <= one.node.start and one.node.end <= other.node.end for other in found
        )]
        if len(outer) != 1:
            raise FactNotFound(f"cog tier {number}'s boost is written {len(outer)} times, not once")
        areas, stats, ranges = _boost(outer[0].node.children[1], marks)
        tiers.append({
            "name": str(names.get(str(number), str(number))).removesuffix("_"),
            "boostChance": outer[0].values["chance"], "areas": areas, "stats": stats, "ranges": ranges,
        })
    fallback = str(last[0]["last"]).removesuffix("_Cog")
    area_names = {
        area: str(coded.get(mark, coded.get(area, fallback))).removesuffix("_Cog").replace("_", " ")
        for area, mark in marks.items()
    }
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
