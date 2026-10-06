"""What Mr Minehead's upgrades screen fills each upgrade's ``$`` with.

The screen lists the upgrades in their own order (place ``n`` on the page shows
``MineheadUPG[GenINFO[23] + n]``), draws ``{`` and ``}`` from the bonus, and then
fills ``$`` by the upgrade's row::

    1 == Math.round(GenINFO[23] + n) && (DT1 = replace(DT1, "$", "" + Math.round(1 + (UpgradeQTY(1) + 1 + ...)))),
    12 == Math.round(GenINFO[23] + n) && (DT1 = replace(DT1, "$", "1.0 1.2 1.4 ...".split(" ")[UpgradeQTY(12)] + "x")),
    26 == Math.round(GenINFO[23] + n) && (DT1 = replace(DT1, "$", "" + Math.round(1e4 * (1 - 1 / (1 + UpgradeQTY(26) / 100))) / 100)),

The record holds, per row, the expression at ``$``; what it stands for (a
curve of the level, a word picked from a list by the level, or the player's
best hit) is decided by `repos.world7.minehead_upgrade_fill_repo`.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.screen_fills import DOLLAR, END, argument, bracket_end
from idleonwikibot.models.base import Model

#: The place on the page, as the drawing code computes the row it shows.
PLACE = r"Math\.round\(\w+\.asNumber\(this\._GenINFO\[23\]\)\+\w+\)"
#: The upgrade's description, where the fills start.
START = re.compile(r'\.h\.MineheadUPG\[' + PLACE + r'\]\[5\]\)')
#: One upgrade's test.
TEST = re.compile(r"(\d+)==" + PLACE + r"&&\(")


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_minehead_upgrade_fills`."""
    starts = list(START.finditer(code))
    if len(starts) != 1:
        raise FactNotFound(f"the Minehead upgrades' descriptions: {len(starts)} matches of the known shape")
    begin = starts[0].end()
    end = code.find(END, begin)
    if end < 0:
        raise FactNotFound("the Minehead upgrades' fills have no end")
    segment = code[begin:end]
    dollar: dict[str, str] = {}
    for test in TEST.finditer(segment):
        body = segment[test.end() - 1:bracket_end(segment, test.end() - 1)]
        fill = DOLLAR.search(body)
        if fill is not None and test.group(1) not in dollar:
            dollar[test.group(1)] = argument(body, fill.end())
    if not dollar:
        raise FactNotFound("the Minehead upgrades' $ fills: none in the known shape")
    return {"dollar": dict(sorted(dollar.items(), key=lambda item: int(item[0])))}


def read_minehead_upgrade_fills(root: Node, source: bytes) -> Record:
    """``{"dollar": {row: expression}}``: what the screen puts at each upgrade's ``$``.

    Raises:
        FactNotFound: If the screen's fills are not in the shape above.
    """
    return _read(text_of(root, source))


class MineheadUpgradeFillsRecord(Model):
    """The ``minehead_upgrade_fills`` record."""

    dollar: dict[str, str]


MINEHEAD_UPGRADE_FILLS = Fact(
    name="minehead_upgrade_fills",
    at=WHOLE_FILE,
    about="what Mr Minehead's upgrades screen fills each upgrade's $ with",
    read=read_minehead_upgrade_fills,
    gives=MineheadUpgradeFillsRecord,
)
