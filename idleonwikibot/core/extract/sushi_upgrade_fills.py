"""What the Sushi Station's Upgrades screen fills each upgrade's ``$`` with.

The screen draws an upgrade's text with ``{`` its bonus (so much per level) and
``}`` one plus that in hundredths, and then fills ``$`` row by row, by the
upgrade's own row in ``SushiUPG``::

    D.contains("2 3 4 5 9 10 11 12".split(" "), ROW) && (DT1 = replace(DT1, "$", ...)),
    ...
    6 == asNumber(ROW) && (DT1 = replace(DT1, "$", "" + Math.round(SushiStuff("MaxCookTier", 0, 0) + 1))),
    36 == asNumber(ROW) && (DT1 = replace(DT1, "$", "" + Math.round(1e4 * (1 - 1 / (1 + SushiStuff("UpgradeQTY", 36, 0) / 100))) / 100)),

where ``ROW`` is ``Research[32][slot]``, the upgrade's row. The record holds,
per row, the expression the screen puts at ``$``, with ``ROW`` written as the
row's own number so a repository can run it (`repos.world7.sushi_upgrade_fills_repo`).
Where a row's fill picks between two formattings of one number (a fuel figure
under and over ten million), the first is kept: both read the same value.

**What an expression stands for is not decided here**: some read only the
upgrade's level, some the station's state. A row the screen does not fill
has no entry, and its ``$`` is not a number the game draws.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record

#: The upgrade's description, where the screen's fills start.
START = re.compile(r'\.h\.SushiUPG\[0\|\w+\.asNumber\((\w+\.engine\.getGameAttribute\("CustomLists"\)\.h\.Research'
                   r'\[32\]\[Math\.round\(\w+\.asNumber\(this\._GenINFO\[145\]\)\+\w+\)\])\)\]\[5\]\)')
#: Where the screen stops filling and starts laying the text out.
END = "this._DL1=[]"
#: A fill of ``$``: the call's opening, up to its expression.
DOLLAR = re.compile(r'\w+\.replace\(this\._DT1,"\$",')


def _group(code: str, at: int) -> int:
    """The index just past the bracket group opening at ``at``, strings skipped."""
    depth, i = 0, at
    while i < len(code):
        char = code[i]
        if char in "([{":
            depth += 1
        elif char in ")]}":
            depth -= 1
            if depth == 0:
                return i + 1
        elif char == '"':
            i = code.index('"', i + 1)
        i += 1
    raise FactNotFound("an unclosed bracket in the sushi upgrades' fills")


def _argument(code: str, at: int) -> str:
    """The call argument starting at ``at``: up to the ``)`` closing its call."""
    depth, i = 0, at
    while i < len(code):
        char = code[i]
        if char in "([{":
            depth += 1
        elif char in ")]}":
            if depth == 0:
                return code[at:i]
            depth -= 1
        elif char == '"':
            i = code.index('"', i + 1)
        i += 1
    raise FactNotFound("an unclosed call in the sushi upgrades' fills")


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_sushi_upgrade_fills`."""
    starts = list(START.finditer(code))
    if len(starts) != 1:
        raise FactNotFound(f"the sushi upgrades' descriptions: {len(starts)} matches of the known shape")
    row_expression = starts[0].group(1)
    begin = starts[0].end()
    end = code.find(END, begin)
    if end < 0:
        raise FactNotFound("the sushi upgrades' fills have no end")
    segment = code[begin:end]
    listed = re.escape(f"{row_expression})")
    tests = [(m, [int(n) for n in m.group(1).split()]) for m in re.finditer(
        r'\w+\.contains\("([\d ]+)"\.split\(" "\),' + re.escape(row_expression) + r'\)&&\(', segment)]
    tests += [(m, [int(m.group(1))]) for m in re.finditer(
        r'(\d+)==\w+\.asNumber\(' + listed + r'&&\(', segment)]
    dollar: dict[str, str] = {}
    for test, rows in tests:
        body = segment[test.end() - 1:_group(segment, test.end() - 1)]
        fill = DOLLAR.search(body)
        if fill is None:
            continue
        expression = _argument(body, fill.end())
        for row in rows:
            if str(row) in dollar:
                raise FactNotFound(f"the sushi upgrades' $: row {row} is filled twice")
            dollar[str(row)] = expression.replace(row_expression, str(row))
    if not dollar:
        raise FactNotFound("the sushi upgrades' $ fills: none in the known shape")
    return {"dollar": dict(sorted(dollar.items(), key=lambda item: int(item[0])))}


def read_sushi_upgrade_fills(root: Node, source: bytes) -> Record:
    """``{"dollar": {row: expression}}``: what the screen puts at each upgrade's ``$``.

    Raises:
        FactNotFound: If the screen's fills are not in the build once, or not
            the shape above.
    """
    return _read(text_of(root, source))


SUSHI_UPGRADE_FILLS = Fact(
    name="sushi_upgrade_fills",
    block=None,
    about="what the Sushi Station's Upgrades screen fills each upgrade's $ with",
    read=read_sushi_upgrade_fills,
)
