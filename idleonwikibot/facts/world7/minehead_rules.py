"""The Research level each Minehead upgrade needs, as ``_customBlock_Minehead("UpgLvREQ")`` computes it.

    m._customBlock_Minehead=function(e,t,i){if("UpgLvREQ"==e)return 1+(3*t+(Math.floor(t/3)+Math.floor(t/11)))

so upgrade ``t`` needs Research level
``base + step * t + floor(t / every) + floor(t / every_2)``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class MineheadRulesRecord(Model):
    """The ``minehead_rules`` record."""

    base: float
    step: float
    every: float
    every_2: float


MINEHEAD_RULES = Fact(
    name="minehead_rules",
    at=Block("Minehead"),
    about="the Research level each Minehead upgrade needs",
    read=Pieces(
        anchor=Literal("UpgLvREQ"),
        pieces=("$base + ($step * $upgrade + (floor($upgrade / $every) + floor($upgrade / $every_2)))",),
        holes={
            "base": Number(),
            "step": Number(),
            "every": Number(),
            "every_2": Number(),
            "upgrade": Code(),
        },
        checks=('upgrade',),
    ),
    gives=MineheadRulesRecord,
    place=Place("Minehead"),
)
