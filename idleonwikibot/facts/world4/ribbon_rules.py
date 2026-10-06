"""How a Cooking ribbon's multiplier grows with its rank, as ``_customBlock_CookingR`` computes it.

    RibbonBonus(r) = 1 + (floor(base*r + floor(r/pair)*(pair_base + pair_step*floor(r/step)))
                         + floor(r/emperor_every) * SetBonus(emperor_set)/emperor_share
                         + floor(r/dream_every) * CloudBonus(dream)
                         + floor(r/jelly_every) * JellyBonus(jelly)) / 100

The last three terms are the Emperor set's bonus, an Equinox dream (1 once
completed) and a Jelly Operator bonus; the fact records which of each, and the
tables that hold their values are read by the repository. ``RibbonsMaxLV`` is
the highest rank a ribbon can reach: ``max_rank``.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

N = r"(\d+(?:\.\d+)?)"
SHAPE = (
    r'"RibbonBonus"==e\)return 1\+\(Math\.floor\(' + N + r"\*t\+Math\.floor\(t/" + N + r"\)\*\(" + N + r"\+"
    + N + r"\*Math\.floor\(t/" + N + r"\)\)\)\+\(Math\.floor\(t/" + N
    + r'\)\*\(m\._customBlock_GetSetBonus\("(\w+)","Bonus",0,0\)/' + N + r"\)\+\(Math\.floor\(t/" + N
    + r'\)\*m\._customBlock_Dreamstuff\("CloudBonus",' + N + r"\)\+Math\.floor\(t/" + N
    + r'\)\*q\._customBlock_JellyOperation\("RoG_BonusQTY",' + N + r",0\)\)\)\)/100;"
)


def read_ribbon_rules(root: Node, source: bytes) -> Record:
    """The constants of ``RibbonBonus`` and the highest rank.

    Raises:
        FactNotFound: If either is not found once in the shape above.
    """
    text = text_of(root, source)
    found = set(re.findall(SHAPE, text))
    most = set(re.findall(r'"RibbonsMaxLV"==e\?(\d+)', text))
    if len(found) != 1 or len(most) != 1:
        raise FactNotFound(f"RibbonBonus: {len(found)} matches; RibbonsMaxLV: {len(most)}")
    (base, pair, pair_base, pair_step, step, emperor_every, emperor_set, emperor_share, dream_every,
     dream, jelly_every, jelly) = found.pop()
    return {
        "base": float(base), "pair": int(pair), "pair_base": float(pair_base),
        "pair_step": float(pair_step), "step": int(step),
        "emperor_every": int(emperor_every), "emperor_set": emperor_set,
        "emperor_share": float(emperor_share),
        "dream_every": int(dream_every), "dream": int(dream),
        "jelly_every": int(jelly_every), "jelly": int(jelly),
        "max_rank": int(most.pop()),
    }


class RibbonRulesRecord(Model):
    """The ``ribbon_rules`` record."""

    base: float
    pair: int
    pair_base: float
    pair_step: float
    step: int
    emperor_every: int
    emperor_set: str
    emperor_share: float
    dream_every: int
    dream: int
    jelly_every: int
    jelly: int
    max_rank: int


RIBBON_RULES = Fact(
    name="ribbon_rules",
    at=WHOLE_FILE,
    about="how a Cooking ribbon's multiplier grows with its rank",
    read=read_ribbon_rules,
    gives=RibbonRulesRecord,
)
