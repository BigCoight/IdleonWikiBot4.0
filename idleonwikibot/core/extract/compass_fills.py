"""What the Wind Walker's Compass screen fills each upgrade's ``$`` with.

The screen draws an upgrade's text with ``{`` its bonus and ``}`` one plus that
in hundredths, and then fills ``$`` by the upgrade's index::

    2 == GenINFO[0] ? (... current element ...)
    : 4 == GenINFO[0] ? DT1 = replace(DT1, "$", "" + CommaNotation(1 / max(1e-7, Windwalker("TempestStoneDropChance", 0, 0))))
    ...
    : 36 == GenINFO[0] && (DT1 = replace(DT1, "$", "" + NotateNumber(100 * (1 - 1 / (1 + Windwalker("CompassBonus", 36, 0) / 100)), "Small")))

The record holds, per upgrade index, the expression the screen puts at ``$``.
**What it stands for is not decided here**: most read the player (a drop
chance, the current element, a stored count), one is the upgrade's own bonus
as a discount. A repository runs them (`repos.misc.compass_upgrade_fill_repo`).
Where a fill writes one of two texts by a test, the first is kept.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record
from idleonwikibot.core.extract.sushi_upgrade_fills import _argument

#: The screen's multiplier fill, which every upgrade gets, just before the
#: ``$`` fills.
START = re.compile(r'this\._DT1=\w+\.replace\(this\._DT1,"\}",\w+\.replace\(""\+\w+\._customBlock_NotateNumber\(1\+'
                   r'\w+\._customBlock_Windwalker\("CompassBonus",\w+\.asNumber\(this\._GenINFO\[0\]\),0\)/100')
#: Where the screen stops filling and lays the text out.
END = "this._DL1=[]"
#: One upgrade's test.
TEST = re.compile(r"(\d+)==this\._GenINFO\[0\](?:\?|&&\()")
#: A fill of ``$``.
DOLLAR = re.compile(r'\w+\.replace\(this\._DT1,"\$",')


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_compass_fills`."""
    starts = list(START.finditer(code))
    if len(starts) != 1:
        raise FactNotFound(f"the compass screen's fills: {len(starts)} matches of the known shape")
    begin = starts[0].end()
    end = code.find(END, begin)
    if end < 0:
        raise FactNotFound("the compass screen's fills have no end")
    segment = code[begin:end]
    tests = list(TEST.finditer(segment))
    dollar: dict[str, str] = {}
    for at, test in enumerate(tests):
        body = segment[test.end():tests[at + 1].start() if at + 1 < len(tests) else len(segment)]
        fill = DOLLAR.search(body)
        if fill is None or test.group(1) in dollar:
            continue
        dollar[test.group(1)] = _argument(body, fill.end())
    if not dollar:
        raise FactNotFound("the compass screen fills no $ in the known shape")
    return {"dollar": dict(sorted(dollar.items(), key=lambda item: int(item[0])))}


def read_compass_fills(root: Node, source: bytes) -> Record:
    """``{"dollar": {index: expression}}``: what the screen puts at each upgrade's ``$``.

    Raises:
        FactNotFound: If the screen's fills are not in the shape above.
    """
    return _read(text_of(root, source))


COMPASS_FILLS = Fact(
    name="compass_fills",
    block=None,
    about="what the Compass screen fills each upgrade's $ with",
    read=read_compass_fills,
)
