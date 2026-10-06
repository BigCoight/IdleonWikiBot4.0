"""What the Fountain's upgrade screen fills each upgrade's ``$`` with, per water.

The screen draws the upgrade under the mouse (``GenINFO[267]``) of the water
on show (``Holes[11][80]``: 0, 1 or 2) with ``{`` its bonus and ``}`` one plus
that in hundredths, then fills ``$`` in three branches, one per water::

    0 == Holes[11][80] ? ( ... 8 == GenINFO[267] && (DT1 = replace(DT1, "$", "" + Math.round(1e4 * Holes2("Fount_CurrencyKEEP")) / 100)), ... )
    : 1 == Holes[11][80] ? ( ... 9 == GenINFO[267] && (DT1 = replace(DT1, "$", "" + Math.round(100 * Holes2("Fount_RoyalMulti")) / 100)), ... )
    : 2 == Holes[11][80] && ( ... )

The record holds, per water and upgrade, the expression at ``$``
(``{"dollar": {"0:8": ...}}``); `repos.world5.hole.fountain_upgrade_fill_repo`
runs them.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.screen_fills import DOLLAR, END, argument
from idleonwikibot.models.base import Model

#: The multiplier fill every upgrade gets, just before the waters' branches.
START = re.compile(r'_customBlock_Holes2\("Fountain_BonTOT",\w+\.asNumber\(\w+\.engine\.getGameAttribute\("Holes"\)'
                   r'\[11\]\[80\]\),\w+\.asNumber\(this\._GenINFO\[267\]\)\)/100,"MultiplierInfo"\),"#",""\)\),')
#: A water's branch.
WATER = re.compile(r'(\d)==\w+\.engine\.getGameAttribute\("Holes"\)\[11\]\[80\]')
#: One upgrade's test.
TEST = re.compile(r"(\d+)==this\._GenINFO\[267\](?:\?|&&\()")


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_fountain_fills`."""
    starts = list(START.finditer(code))
    if len(starts) != 1:
        raise FactNotFound(f"the Fountain screen's fills: {len(starts)} matches of the known shape")
    begin = starts[0].end()
    end = code.find(END, begin)
    if end < 0:
        raise FactNotFound("the Fountain screen's fills have no end")
    segment = code[begin:end]
    waters = list(WATER.finditer(segment))
    if [one.group(1) for one in waters] != ["0", "1", "2"]:
        raise FactNotFound(f"the Fountain screen's waters: {[one.group(1) for one in waters]}")
    dollar: dict[str, str] = {}
    for at, water in enumerate(waters):
        body = segment[water.end():waters[at + 1].start() if at + 1 < len(waters) else len(segment)]
        tests = list(TEST.finditer(body))
        for k, test in enumerate(tests):
            part = body[test.end():tests[k + 1].start() if k + 1 < len(tests) else len(body)]
            fill = DOLLAR.search(part)
            key = f"{water.group(1)}:{test.group(1)}"
            if fill is not None and key not in dollar:
                dollar[key] = argument(part, fill.end())
    if not dollar:
        raise FactNotFound("the Fountain screen fills no $ in the known shape")
    return {"dollar": dollar}


def read_fountain_fills(root: Node, source: bytes) -> Record:
    """``{"dollar": {"water:upgrade": expression}}``.

    Raises:
        FactNotFound: If the screen's fills are not in the shape above.
    """
    return _read(text_of(root, source))


class FountainFillsRecord(Model):
    """The ``fountain_fills`` record."""

    dollar: dict[str, str]


FOUNTAIN_FILLS = Fact(
    name="fountain_fills",
    at=WHOLE_FILE,
    about="what the Fountain's upgrade screen fills each upgrade's $ with",
    read=read_fountain_fills,
    gives=FountainFillsRecord,
)
