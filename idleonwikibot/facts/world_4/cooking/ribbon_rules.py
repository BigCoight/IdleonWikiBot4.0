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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int, Number, Text
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The ribbon's rank, a name only within the rule.
RANK = "$rank"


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
    read=Pieces(
        anchor=(Literal("RibbonBonus"), Literal("RibbonsMaxLV")),
        pieces=(
            f"1 + (floor($base * {RANK} + floor({RANK} / $pair) * ($pair_base + $pair_step * floor({RANK} / $step)))"
            f" + (floor({RANK} / $emperor_every) * (GetSetBonus($emperor_set, \"Bonus\", 0, 0) / $emperor_share)"
            f" + (floor({RANK} / $dream_every) * Dreamstuff(\"CloudBonus\", $dream)"
            f" + floor({RANK} / $jelly_every) * JellyOperation(\"RoG_BonusQTY\", $jelly, 0)))) / 100",
            Same('$_ == "RibbonsMaxLV" ? $max_rank : $_'),
        ),
        holes={
            "base": Number(),
            "pair": Int(),
            "pair_base": Number(),
            "pair_step": Number(),
            "step": Int(),
            "emperor_every": Int(),
            "emperor_set": Text(),
            "emperor_share": Number(),
            "dream_every": Int(),
            "dream": Int(),
            "jelly_every": Int(),
            "jelly": Int(),
            "max_rank": Int(),
            "rank": Code(),
        },
        checks=('rank',),
    ),
    gives=RibbonRulesRecord,
    place=Place("Cooking"),
)
