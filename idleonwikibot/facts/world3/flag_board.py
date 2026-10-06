"""The Construction board's shape, from the screen that draws it.

The cog board draws its main slots ``96 > e`` at ``x = 188 + 47 * (t - 12 *
Math.floor(t / 12))``, twelve to a row, and, once Research opens them, its tiny
slots ``24 > e`` from slot ``96 + t``, at ``x = 157 + 592 * Math.floor(t / 12)``:
two columns of twelve, one either side. A new account's ``FlagUnlock`` starts
the board's centre open (``-11``)::

    28 <= (i = e++) && 31 >= i || 40 <= i && 43 >= i || ... ? FlagUnlock.push(-11)

so those slots need no flag.
"""

from __future__ import annotations

import re

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

UNLOCK = r"a\.engine\.getGameAttribute\(\"FlagUnlock\"\)"
MAIN = re.compile(
    rf"e=0;(\d+)>e;\)t=e\+\+,-11=={UNLOCK}\[t\]&&\(this\._UIinventory9\[12\]\[t\]=k\._customBlock_addImgInst\(\"CogSq1\.png\"\)\),"
    r"c\.attachImageToActor\(this\._UIinventory9\[12\]\[t\],this\.actor,Math\.round\(\d+\+\d+\*\(t-(\d+)\*Math\.floor\(t/\d+\)\)\)"
)
TINY = re.compile(
    r"for\(e=0;(\d+)>e;\)t=e\+\+,this\._DRI2=(\d+)\+t,this\._UIinventory9\[12\]\[0\|this\._DRI2\]="
    r"k\._customBlock_addImgInst\(\"CogSq_S0\.png\"\).{0,500}?Math\.round\(\d+\+\d+\*Math\.floor\(t/(\d+)\)\)",
    re.S,
)
OPEN = re.compile(rf"if\(0=={UNLOCK}\.length\)for\(e=0;\d+>e;\)(.{{0,200}}?)\?{UNLOCK}\.push\(-11\)")
RANGE = re.compile(r"(\d+)<=\(?i(?:=e\+\+\))?&&(\d+)>=i")


def _once(pattern: re.Pattern[str], text: str, what: str) -> tuple[str, ...]:
    found = set(pattern.findall(text))
    if len(found) != 1:
        raise FactNotFound(f"the cog board's {what} is drawn {len(found)} ways, not one")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_flag_board(root: Node, source: bytes) -> Record:
    """``{"main": n, "perRow": n, "tiny": n, "tinyFrom": n, "perColumn": n, "open": [slot, ...]}``.

    Raises:
        FactNotFound: If the main or tiny slots' drawing, or the open centre,
            is not found once.
    """
    text = source.decode("utf-8", "replace")
    main, per_row = _once(MAIN, text, "main board")
    tiny, tiny_from, per_column = _once(TINY, text, "tiny column")
    (ranges,) = _once(OPEN, text, "open centre")
    opened = [slot for low, high in RANGE.findall(ranges) for slot in range(int(low), int(high) + 1)]
    if not opened:
        raise FactNotFound("the cog board's open centre names no slot")
    return {"main": int(main), "perRow": int(per_row), "tiny": int(tiny), "tinyFrom": int(tiny_from),
            "perColumn": int(per_column), "open": opened}


class FlagBoardRecord(Model):
    """The ``flag_board`` record."""

    main: int
    per_row: int
    tiny: int
    tiny_from: int
    per_column: int
    open_: list[int] = Field(alias='open')


FLAG_BOARD = Fact(
    name="flag_board",
    at=WHOLE_FILE,
    about="the Construction board's slots, its tiny columns and the centre a new account starts with open",
    read=read_flag_board,
    gives=FlagBoardRecord,
)
