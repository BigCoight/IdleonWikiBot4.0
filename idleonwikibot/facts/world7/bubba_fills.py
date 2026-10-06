"""What two of Bubba's upgrade texts are filled with, as ``_customBlock_Bubbastuff`` computes them.

    "DailyPetting":              Math.ceil(Log2(level) + Math.min(level, 3))
    "DailyPet_HappinessFromUpg": (Math.min(1, B) + B/(B + 200)*2) * ...   (B the upgrade's bonus)

so Happi Boi's pats are ``log2(level) + min(level, pats_cap)`` rounded up, and
Buyer Grin's Happiness per upgrade is ``min(1, B) + happiness_most * B /
(B + happiness_half)``. The screen draws ``$`` as a discount for the upgrades
at ``discounts``::

    4==this._GenINFO[151]||18==this._GenINFO[151]||26==this._GenINFO[151] ? replace("$", 1 - 1/(1 + B/100)) : ...
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

NUMBER = r"(\d+(?:\.\d+)?)"
BONUS = r'm\._customBlock_Bubbastuff\("TotUpgBonus",5,0\)'


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} rules of the known shape")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_bubba_fills(root: Node, source: bytes) -> Record:
    """``{"pats_cap", "happiness_most", "happiness_half", "discounts"}``.

    Raises:
        FactNotFound: If a branch is missing or not the shape above.
    """
    text = text_of(root, source)
    pats = _one(
        r'"DailyPetting"==e\)return Math\.ceil\(k\._customBlock_Log2\(m\._customBlock_Bubbastuff\("RealLV",1,0\)\)'
        r'\+Math\.min\(m\._customBlock_Bubbastuff\("RealLV",1,0\),' + NUMBER + r"\)\)",
        text, "DailyPetting",
    )
    happiness = _one(
        r'"DailyPet_HappinessFromUpg"==e\)return\(Math\.min\(1,' + BONUS + r"\)\+" + BONUS + r"/\(" + BONUS
        + r"\+" + NUMBER + r"\)\*" + NUMBER + r"\)",
        text, "DailyPet_HappinessFromUpg",
    )
    tests = _one(
        r"((?:\d+==this\._GenINFO\[151\]\|\|)*\d+==this\._GenINFO\[151\])\?this\._DT1=y\.replace\(this\._DT1,"
        r'"\$",""\+Math\.floor\(1e4\*\(1-1/\(1\+m\._customBlock_Bubbastuff\("TotUpgBonus"',
        text, "Bubba's discounts",
    )[0]
    return {
        "pats_cap": float(pats[0]),
        "happiness_half": float(happiness[0]),
        "happiness_most": float(happiness[1]),
        "discounts": sorted(int(one) for one in re.findall(r"(\d+)==this", tests)),
    }


class BubbaFillsRecord(Model):
    """The ``bubba_fills`` record."""

    pats_cap: float
    happiness_half: float
    happiness_most: float
    discounts: list[int]


BUBBA_FILLS = Fact(
    name="bubba_fills",
    at=WHOLE_FILE,
    about="what Happi Boi's and Buyer Grin's texts are filled with",
    read=read_bubba_fills,
    gives=BubbaFillsRecord,
)
