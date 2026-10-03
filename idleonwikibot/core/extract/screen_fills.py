"""What an upgrades screen fills each upgrade's ``$`` with, read out of its drawing code.

Several of the game's upgrade screens draw a row the same way: the upgrade's
text from its list (``SushiUPG``, ``JellyUPG``), ``{`` filled with its bonus
and ``}`` with one plus that in hundredths, and then ``$`` filled row by row,
by the upgrade's own row in that list::

    DT1 = "" + string(SushiUPG[0 | asNumber(ROW)][5]), ...
    D.contains("2 3 4 5".split(" "), ROW) && (DT1 = replace(DT1, "$", ...)),
    6 == asNumber(ROW) && (DT1 = replace(DT1, "$", "" + Math.round(SushiStuff("MaxCookTier", 0, 0) + 1))),
    10 == ROW && (DT1 = replace(DT1, "$", ...)),
    ...
    this._DL1 = []

where ``ROW`` is ``Research[n][Math.round(GenINFO[g] + i)]``, the row listed in
the screen's place ``i``. :func:`read_screen_fills` returns, per row, the
expression the screen puts at ``$``, with ``ROW`` written as the row's own
number so a repository can run it. Where a fill picks between two formattings
of one number, the first is kept: both read the same value.

**What an expression stands for is not decided here**: some read only the
upgrade's level, some the screen's state. A row the screen does not fill has
no entry.
"""

from __future__ import annotations

import re

from idleonwikibot.core.extract.facts import FactNotFound, Record

#: The row a screen place lists, as the drawing code reads it.
ROW = (r'\w+\.engine\.getGameAttribute\("CustomLists"\)\.h\.Research\[\d+\]'
       r'\[Math\.round\(\w+\.asNumber\(this\._GenINFO\[\d+\]\)\+\w+\)\]')
#: Where the screen stops filling and starts laying the text out.
END = "this._DL1=[]"
#: A fill of ``$``: the call's opening, up to its expression.
DOLLAR = re.compile(r'\w+\.replace\(this\._DT1,"\$",')


def bracket_end(code: str, at: int) -> int:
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
    raise FactNotFound("an unclosed bracket in a screen's fills")


def argument(code: str, at: int) -> str:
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
    raise FactNotFound("an unclosed call in a screen's fills")


def read_screen_fills(code: str, upgrades: str) -> Record:
    """``{"dollar": {row: expression}}`` for the screen drawing list ``upgrades``.

    Raises:
        FactNotFound: If the screen's fills are not in the build once, or not
            the shape above.
    """
    start = re.compile(r"\.h\." + re.escape(upgrades) + r"\[0\|\w+\.asNumber\((" + ROW + r")\)\]\[5\]\)")
    starts = list(start.finditer(code))
    if len(starts) != 1:
        raise FactNotFound(f"the {upgrades} screen's descriptions: {len(starts)} matches of the known shape")
    row_expression = starts[0].group(1)
    begin = starts[0].end()
    end = code.find(END, begin)
    if end < 0:
        raise FactNotFound(f"the {upgrades} screen's fills have no end")
    segment = code[begin:end]
    row = re.escape(row_expression)
    tests = [(m, [int(n) for n in re.findall(r"\d+", m.group(1))]) for m in re.finditer(
        r'\w+\.contains\((\[[^\]]*\]|"[\d ]+"\.split\(" "\)),' + row + r'\)&&\(', segment)]
    tests += [(m, [int(m.group(1))]) for m in re.finditer(
        r"(\d+)==(?:\w+\.asNumber\(" + row + r"\)|" + row + r")&&\(", segment)]
    dollar: dict[str, str] = {}
    for test, rows in tests:
        body = segment[test.end() - 1:bracket_end(segment, test.end() - 1)]
        fill = DOLLAR.search(body)
        if fill is None:
            continue
        expression = argument(body, fill.end())
        for one in rows:
            if str(one) in dollar:
                raise FactNotFound(f"the {upgrades} screen's $: row {one} is filled twice")
            dollar[str(one)] = expression.replace(row_expression, str(one))
    if not dollar:
        raise FactNotFound(f"the {upgrades} screen's $ fills: none in the known shape")
    return {"dollar": dict(sorted(dollar.items(), key=lambda item: int(item[0])))}
