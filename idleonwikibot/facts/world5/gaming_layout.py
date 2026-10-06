"""Where Gaming's Palette colours and Superbits sit on their screens, as the code draws them.

The Palette draws colour ``s`` at::

    x = x0 + floor((s + .5) / per_row) % 2 * shift + step * ceil(s - floor(per_row * floor((s + .5) / per_row)))
    y = y0 + row_step * floor((s + .5) / per_row)

so rows alternate between ``floor(per_row)`` and ``ceil(per_row)`` colours,
every other row shifted by ``shift`` (half a ``step``).

The Superbits screen draws a page of ``page`` upgrades, ``page * p + r`` on
page ``p``, in rows of ``columns`` (an upgrade opens once the one ``columns``
before it, above it, is bought).
"""

from __future__ import annotations

import re

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

N = r"(-?\d*\.?\d+)"


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} matches of the known shape")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_gaming_layout(root: Node, source: bytes) -> Record:
    """``{"palette": {"per_row", "shift", "step"}, "superbits": {"page", "columns"}}``.

    Raises:
        FactNotFound: If either screen's placement is not the shape above.
    """
    text = text_of(root, source).replace("c.asNumber", "")
    per, shift, step, per2 = _one(
        r"attachImageToActor\(this\._UIinventory13\[40\]\[s\],this\.actor,Math\.round\(\d+\+Math\.floor\(\(s\+\.5\)/"
        + N + r"\)%2\*" + N + r"\+" + N + r"\*Math\.ceil\(s-Math\.floor\(" + N, text, "the Palette's placement")
    if per != per2:
        raise FactNotFound(f"the Palette's rows are {per} and {per2} wide")
    page, columns = _superbits(text)
    return {"palette": {"per_row": float(per), "shift": float(shift), "step": float(step)},
            "superbits": {"page": int(page), "columns": int(columns)}}


def _superbits(text: str) -> tuple[str, str]:
    page = _one(r'h\.GamingUpg\[r\+(\d+)\*\(this\._GenINFO\[203\]\)\|0\]\[3\]', text, "the Superbits page")[0]
    columns = _one(r"i=0;" + page + r">i;\)\{var r=i\+\+;if\(this\._DN1=0,0<=r-(\d+)&&", text,
                   "the Superbits rows")[0]
    return page, columns


class GamingLayoutPalette(Model):
    """``GamingLayoutRecord.palette``."""

    per_row: float
    shift: float
    step: float


class GamingLayoutSuperbits(Model):
    """``GamingLayoutRecord.superbits``."""

    page: int
    columns_: int = Field(alias="columns")


class GamingLayoutRecord(Model):
    """The ``gaming_layout`` record."""

    palette: GamingLayoutPalette
    superbits: GamingLayoutSuperbits


GAMING_LAYOUT = Fact(
    name="gaming_layout",
    at=WHOLE_FILE,
    about="where Gaming's Palette colours and Superbits sit on their screens",
    read=read_gaming_layout,
    gives=GamingLayoutRecord,
)
