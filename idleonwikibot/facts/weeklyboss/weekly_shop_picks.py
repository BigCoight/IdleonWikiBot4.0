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

import re

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The shop's list, whose screen holds the picks.
SHOP = "WeeklySHOP"

SEED = re.compile(r"this\._GenINFO\.push\(Math\.floor\((\d+(?:e\d+)?)\*u\.getRandom\(\)\)\)")
DEFAULT = re.compile(r"a\.engine\.gameAttributes\.h\.DummyNumber2=(\d+),0>=")
LADDER = re.compile(
    r'0>=c\.asNumber\(a\.engine\.getGameAttribute\("KillsLeft2Advance"\)\[(\d+)\]\[0\]\)'
    r"&&\(a\.engine\.gameAttributes\.h\.DummyNumber2=(\d+)\)"
)
PICK = re.compile(r"this\._GenINFO\.push\((Math\.max\(1,Math\.min\(\d+,Math\.floor\([^;]*?DummyNumber2\"\)\)\)\)\))\)")
GIVE = re.compile(r'GiveItem\("(\w+)"\+h\.string\(this\._GenINFO\[(\d+)\]\)')


def _screen(root: Node, source: bytes) -> str:
    """The text of the behaviour whose code reads the shop's list and hands out its picks."""
    found = [
        text_of(one["object"], source)
        for one in matches(root, '((object (pair key: (property_identifier) @name)) @object (#eq? @name "init"))')
        if SHOP.encode() in source[one["object"].start_byte : one["object"].end_byte]
        and b"DummyNumber2" in source[one["object"].start_byte : one["object"].end_byte]
    ]
    found = [text for text in found if GIVE.search(text) and PICK.search(text)]
    if len(found) != 1:
        raise FactNotFound(f"{len(found)} behaviours pick the {SHOP} items, not one")
    return found[0]


def read_weekly_shop_picks(root: Node, source: bytes) -> Record:
    """``{"seed", "default", "ladder", "picks": {prefix: expression}}``.

    Raises:
        FactNotFound: If the seed, the ladder or a pick is not found as above.
    """
    screen = _screen(root, source)
    start = screen.rfind("this._GenINFO=[]", 0, PICK.search(screen).start())  # type: ignore[union-attr]
    if start < 0:
        raise FactNotFound("the weekly screen's _GenINFO is not built before its picks")
    seeds = SEED.findall(screen[start:])
    defaults = DEFAULT.findall(screen[start:])
    ladder = [{"map": int(at), "level": int(level)} for at, level in LADDER.findall(screen[start:])]
    if len(set(seeds)) != 1 or len(set(defaults)) != 1 or not ladder:
        raise FactNotFound("the weekly screen's seed or progress ladder is not found once")
    pushes = [m.start() for m in re.finditer(r"this\._GenINFO\.push\(", screen[start:])]
    entries = {}
    for found in PICK.finditer(screen[start:]):
        entries[pushes.index(found.start())] = found.group(1)
    picks = {}
    for prefix, at in dict.fromkeys(GIVE.findall(screen)):
        if int(at) not in entries:
            raise FactNotFound(f"the shop hands out {prefix} by _GenINFO[{at}], which no pick fills")
        picks[prefix] = entries[int(at)]
    if not picks:
        raise FactNotFound("the weekly shop hands out no picked item")
    return {"seed": float(seeds[0]), "default": int(defaults[0]), "ladder": ladder, "picks": picks}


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
