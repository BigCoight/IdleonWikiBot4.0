"""Which Gold Food and Statue the Weekly Battles shop sells, from its own code.

The shop's screen draws a week's seed, ``S = floor(1000 * random())``
(``_GenINFO[37]``), and from it each pick's number:

    DummyNumber2 = 1, and 2, 3, 4, 5 once KillsLeft2Advance[0], [50], [100], [150] reach 0;
    _GenINFO.push(Math.max(1, Math.min(10, Math.floor(S / 1e3 * (3 + 2 * DummyNumber2)))));

and the shop hands out the item named by its prefix and the pick
(``GiveItem("FoodG" + _GenINFO[43], 100)``). The record is each prefix's
expression, as the bundle writes it, the seed's range, and the progress
ladder: each map whose portal raises ``DummyNumber2`` to a level.
"""

from __future__ import annotations

from typing import Any

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import canonical_of
from idleonwikibot.facts.shapes.holes import HoleRefused, Int, Number, Text
from idleonwikibot.facts.shapes.pattern import matches as matched
from idleonwikibot.facts.shapes.pattern import pattern
from idleonwikibot.models._core.base import Model

#: The shop's list, whose screen holds the picks.
SHOP = "WeeklySHOP"
#: A behaviour's methods, by its ``init``.
BEHAVIOURS = '((object (pair key: (property_identifier) @name)) @object (#eq? @name "init"))'
#: ``this._GenINFO.push(...)`` and ``this._GenINFO = []``, the screen's own list.
PUSH = (
    "((call_expression function: (member_expression object: (member_expression object: (this)"
    ' property: (property_identifier) @list) property: (property_identifier) @push) arguments: (arguments (_) @value))'
    ' @call (#eq? @list "_GenINFO") (#eq? @push "push"))'
)
RESET = (
    "((assignment_expression left: (member_expression object: (this) property: (property_identifier) @list)"
    ' right: (array) @empty) @set (#eq? @list "_GenINFO"))'
)
PICK = "max(1, min($_, floor($$$)))"
SEED = "floor(engine.getRandom() * $seed)"
LADDER = "0 >= KillsLeft2Advance[$map][0] && (DummyNumber2 = $level)"
GIVE = "GiveItem($prefix + this._GenINFO[$at], $_)"


def _read(wanted: str, node: Canon, holes: dict[str, Any]) -> list[dict[str, Any]]:
    """Every reading of ``wanted`` in ``node``: each match whose holes read."""
    found = []
    shape = pattern(wanted)
    for one in node.walk():
        for binding in matched(shape, one):
            try:
                found.append({"at": one.start, **{name: holes[name].read(code) for name, code in binding.items()}})
            except HoleRefused:
                continue
    return found


def _names_dummy(node: Canon) -> bool:
    return any(one.label == "DummyNumber2" for one in node.walk())


def _screen(root: Node, source: bytes) -> Node:
    """The behaviour whose code reads the shop's list and hands out its picks."""
    found = []
    for one in matches(root, BEHAVIOURS):
        methods = one["object"]
        if not matches(methods, f'((property_identifier) @p (#eq? @p "{SHOP}"))'):
            continue
        tree = canonical_of(methods)
        if _read(GIVE, tree, {"prefix": Text(), "at": Int(0, 9999)}) and any(
            _names_dummy(value) for value in (canonical_of(push["value"]) for push in matches(methods, PUSH))
            if matched(pattern(PICK), value)
        ):
            found.append(methods)
    if len(found) != 1:
        raise FactNotFound(f"{len(found)} behaviours pick the {SHOP} items, not one")
    return found[0]


def _default(tree: Canon, start: int) -> set[int]:
    """``DummyNumber2 = n`` straight before the ladder's first ``0 >= ...`` test."""
    found = set()
    for one in tree.walk():
        if one.kind != "seq" or one.start < start:
            continue
        for set_, following in zip(one.children, one.children[1:], strict=False):
            test = following.children[0] if following.kind == "binary" and following.label == "&&" else following
            if set_.kind == "assign" and len(set_.children) == 2 and text(set_.children[0]) == "DummyNumber2" \
                    and set_.children[1].kind == "num" and test.kind == "binary" and test.label in {">=", "<="}:
                found.add(int(set_.children[1].value or 0))
    return found


def read_weekly_shop_picks(root: Node, source: bytes) -> Record:
    """``{"seed", "default", "ladder", "picks": {prefix: expression}}``.

    Raises:
        FactNotFound: If the seed, the ladder or a pick is not found as above.
    """
    screen = _screen(root, source)
    pushes = sorted(matches(screen, PUSH), key=lambda one: one["call"].start_byte)
    picks = [one for one in pushes if matched(pattern(PICK), canonical_of(one["value"])) and _names_dummy(canonical_of(one["value"]))]
    resets = [one["set"].start_byte for one in matches(screen, RESET) if one["set"].start_byte < picks[0]["call"].start_byte]
    if not resets:
        raise FactNotFound("the weekly screen's _GenINFO is not built before its picks")
    start = max(resets)
    listed = [one for one in pushes if one["call"].start_byte > start]
    tree = canonical_of(screen)
    seeds = {one["seed"] for push in listed for one in _read(SEED, canonical_of(push["value"]), {"seed": Number(0, 1e9)})}
    defaults = _default(tree, start)
    ladder = [{"map": one["map"], "level": one["level"]} for one in _read(LADDER, tree, {"map": Int(0, 9999), "level": Int(0, 99)})
              if one["at"] > start]
    if len(seeds) != 1 or len(defaults) != 1 or not ladder:
        raise FactNotFound("the weekly screen's seed or progress ladder is not found once")
    entries = {index: text_of(one["value"], source) for index, one in enumerate(listed) if one in picks}
    picked: dict[str, str] = {}
    for one in _read(GIVE, tree, {"prefix": Text(), "at": Int(0, 9999)}):
        if one["prefix"] in picked:
            continue
        if one["at"] not in entries:
            raise FactNotFound(f"the shop hands out {one['prefix']} by _GenINFO[{one['at']}], which no pick fills")
        picked[one["prefix"]] = entries[one["at"]]
    if not picked:
        raise FactNotFound("the weekly shop hands out no picked item")
    return {"seed": float(seeds.pop()), "default": defaults.pop(), "ladder": ladder, "picks": picked}


class Ladder(Model):
    """One of ``WeeklyShopPicksRecord.ladder``."""

    map_: int = Field(alias='map')
    level: int


class WeeklyShopPicksRecord(Model):
    """The ``weekly_shop_picks`` record."""

    seed: float
    default: int
    ladder: list[Ladder]
    picks: dict[str, str]


WEEKLY_SHOP_PICKS = Fact(
    name="weekly_shop_picks",
    at=WHOLE_FILE,
    about="which Gold Food and Statue the Weekly Battles shop sells, by the account's progress",
    read=read_weekly_shop_picks,
    gives=WeeklyShopPicksRecord,
)
