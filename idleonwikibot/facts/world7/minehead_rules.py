"""The Research level each Minehead upgrade needs, as ``_customBlock_Minehead("UpgLvREQ")`` computes it.

    m._customBlock_Minehead=function(e,t,i){if("UpgLvREQ"==e)return 1+(3*t+(Math.floor(t/3)+Math.floor(t/11)))

so upgrade ``t`` needs Research level
``base + step * t + floor(t / every) + floor(t / every_2)``.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

NUMBER = r"(\d+(?:\.\d+)?)"


def read_minehead_rules(root: Node, source: bytes) -> Record:
    """``{"base", "step", "every", "every_2"}``.

    Raises:
        FactNotFound: If the branch is missing or not the shape above.
    """
    found = set(re.findall(
        r'_customBlock_Minehead=function\(e,t,i\)\{if\("UpgLvREQ"==e\)return ' + NUMBER + r"\+\(" + NUMBER
        + r"\*t\+\(Math\.floor\(t/" + NUMBER + r"\)\+Math\.floor\(t/" + NUMBER + r"\)\)\)",
        text_of(root, source),
    ))
    if len(found) != 1:
        raise FactNotFound(f"Minehead UpgLvREQ: {len(found)} rules of the known shape")
    base, step, every, every_2 = (float(one) for one in found.pop())
    return {"base": base, "step": step, "every": every, "every_2": every_2}


class MineheadRulesRecord(Model):
    """The ``minehead_rules`` record."""

    base: float
    step: float
    every: float
    every_2: float


MINEHEAD_RULES = Fact(
    name="minehead_rules",
    at=WHOLE_FILE,
    about="the Research level each Minehead upgrade needs",
    read=read_minehead_rules,
    gives=MineheadRulesRecord,
)
