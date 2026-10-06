"""What Orion's upgrade texts are filled with, as his screen computes them.

The screen fills an upgrade's text (``Owlz[i][5]``, level ``LV``)::

    "{": Math.pow(Math.round(3 + 2*OwlMegafeather(6)), resets + 1)
    "}": c.asNumber("1 0 5 10 0 5 1 20 0".split(" ")[i]) * LV
    "@": Math.floor(1e4*(1 - 1/(1 + 10*LV/100)))/100

so ``}`` is ``per_level[i]`` per level, ``@`` a discount of ``discount_per_level``
per level, and ``{`` the restart multiplier, ``restart_base`` to the power of
the resets made plus one.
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
from idleonwikibot.models.world7.orion_fills import OrionFills

SLOT = r'c\.asNumber\(a\.engine\.getGameAttribute\("OptionsListAccount"\)\[254\+i\]\)'


def _one(pattern: str, text: str, what: str) -> str:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} different fills")
    return str(found.pop())


def read_orion_fills(root: Node, source: bytes) -> Record:
    """``{"per_level", "discount_per_level", "restart_base"}``.

    Raises:
        FactNotFound: If a fill is missing or not the shape above.
    """
    text = text_of(root, source)
    per = _one(r'c\.asNumber\("([\d .]+)"\.split\(" "\)\[i\]\)\*' + SLOT, text, "Orion's }")
    discount = _one(r"Math\.floor\(1e4\*\(1-1/\(1\+(\d+)\*" + SLOT + r"/100\)\)\)/100", text, "Orion's @")
    restart = _one(r'Math\.pow\(Math\.round\((\d+)\+\d+\*m\._customBlock_Summoning\("OwlMegafeather",6,0\)\)', text,
                   "Orion's {")
    return {
        "per_level": [float(one) for one in per.split()],
        "discount_per_level": float(discount),
        "restart_base": float(restart),
    }


ORION_FILLS = Fact(
    name="orion_fills",
    at=WHOLE_FILE,
    about="what Orion's upgrade texts are filled with",
    read=read_orion_fills,
    gives=OrionFills,
    publish=OneRow("orion", category="Worlds/7"),
)
