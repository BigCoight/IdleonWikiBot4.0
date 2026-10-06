"""What Research's grid squares are filled with, as ``_customBlock_ResearchStuff`` computes them.

The grid screen draws a square's text with ``{`` its bonus (its value per level
times its level, times multipliers read from a save), ``}`` one plus that in
hundredths, ``|`` its level, and ``$`` ``Grid_Bonus(square, 2)``::

    2==i ? 31==t ? 25*Research[0][t] : 67==t||... ? bonus*crowns : ... : bonus

so a square listed in ``dollar_scales`` fills ``$`` with that number times its
level, and every other square's ``$`` (and its ``^`` and ``&``) follows a
count from a save. One square fills ``<`` with one of two sentences, by whether
a companion is owned; owning it with the square levelled also raises every
grid bonus by ``arctis.all_bonus`` percent (``Grid_Bonus_Allmulti``).

``LegendTalent_MaxLV`` raises the Max LV of the Legend Talents listed per
square by that square's level: ``legend_talents``.

The grid is ``width`` squares wide: ``Grid_CanWeSelect`` finds a square's
neighbours at ``t % width`` and ``t - width``, and clamps to the last square,
``size - 1``.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.world7.research_grid_fills import ResearchGridFills

RESEARCH = 'm._customBlock_ResearchStuff('


def _plain(text: str) -> str:
    return text.replace("a.engine.getGameAttribute(", "GA(").replace("c.asNumber", "")


def _dollar_scales(code: str) -> dict[str, int]:
    at = code.find('if("Grid_Bonus"==e)return 1==i?')
    if at < 0:
        raise FactNotFound("Grid_Bonus is not in the known shape")
    body = code[at:at + 900]
    found = re.findall(r'(\d+)==t\?(\d+)\*\(GA\("Research"\)\[0\]\[0\|t\]\)', body)
    if not found:
        raise FactNotFound("Grid_Bonus fills $ by no square's level")
    return {square: int(scale) for square, scale in found}


def _legend_talents(code: str) -> dict[str, list[int]]:
    found = re.findall(r'D\.contains\(\[([^\]]*)\],""\+t\)\?Math\.floor\(' + re.escape(RESEARCH)
                       + r'"Grid_Bonus",(\d+),1\)', code)
    if not found:
        raise FactNotFound("LegendTalent_MaxLV raises no talent by a grid square")
    return {square: [int(one) for one in re.findall(r'"(\d+)"', listed)] for listed, square in found}


def _arctis(code: str) -> Record:
    square, companion, owned, other = _one(
        r'(\d+)==this\._GenINFO\[1\]&&\(1==m\._customBlock_Companions\((\d+)\)\?this\._DT1=y\.replace\('
        r'this\._DT1,"<","([^"]*)"\):this\._DT1=y\.replace\(this\._DT1,"<","([^"]*)"\)\)', code, "the < fill")
    boost = _one(r'(\d+)\*Math\.min\(1,\(GA\("Research"\)\[0\]\[' + square + r'\]\)\*m\._customBlock_Companions\('
                 + companion + r'\)\)', code, "Grid_Bonus_Allmulti's companion term")[0]
    return {"square": int(square), "companion": int(companion), "owned": owned.replace("_", " "),
            "other": other.replace("_", " "), "all_bonus": int(boost)}


def _shape(code: str) -> Record:
    at = code.find('if("Grid_CanWeSelect"==e)')
    if at < 0:
        raise FactNotFound("Grid_CanWeSelect is not in the code")
    body = code[at:at + 1500]
    widths = {int(one) for one in re.findall(r"t%(\d+)", body)}
    lasts = {int(one) for one in re.findall(r"Math\.min\((\d+),Math\.round\(t", body)}
    if len(widths) != 1 or len(lasts) != 1:
        raise FactNotFound(f"Grid_CanWeSelect: widths {sorted(widths)}, last squares {sorted(lasts)}")
    return {"width": widths.pop(), "size": lasts.pop() + 1}


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} matches of the known shape")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_research_grid_fills(root: Node, source: bytes) -> Record:
    """``{"dollar_scales", "legend_talents", "arctis", "width", "size"}``.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    code = _plain(text_of(root, source))
    return {
        "dollar_scales": _dollar_scales(code),
        "legend_talents": _legend_talents(code),
        "arctis": _arctis(code),
        **_shape(code),
    }


RESEARCH_GRID_FILLS = Fact(
    name="research_grid_fills",
    at=WHOLE_FILE,
    about="what Research's grid squares are filled with",
    read=read_research_grid_fills,
    gives=ResearchGridFills,
    publish=OneRow("grid", category="Worlds/7"),
)
