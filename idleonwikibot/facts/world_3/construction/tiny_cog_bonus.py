"""What a Tiny Cog gives, by its kind and tier, and what the board calls each kind.

The board writes a Tiny Cog's bonus as::

    NotateNumber(1 + ResearchStuff("SmallCogBonus", kind, tier) / 100) +
        ["x_Total_Flaggy_Rate", "x_Total_Build_Rate", "x_Total_Construction_XP_"][kind]

with the kind its letter's place in ``Number2Letter`` and the tier its digit
(0 for T1). The record holds the ``SmallCogBonus`` branch, to run, and the
three labels, each kind's.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.rule_expressions import RulesRead
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Strings
from idleonwikibot.facts.shapes.join import InBlock, Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.values import dug, entries, table
from idleonwikibot.repos._core.places import Place


def _record(parts: dict[str, Json]) -> Record:
    """``{"block": "ResearchStuff", "rules": {"SmallCogBonus": ...}, "labels": [...]}``."""
    return {
        **table(parts, "rules"),
        "labels": [dug(one, str).replace("_", " ").strip() for one in entries(parts, "labels", "labels")],
    }


class TinyCogBonusRulesRecord(Rules):
    """The ``tiny_cog_bonus`` record: its rules, and what it holds beside them."""

    labels: list[str]


TINY_COG_BONUS = Fact(
    name="tiny_cog_bonus",
    at=WHOLE_FILE,
    about="a Tiny Cog's bonus by its kind and tier, and each kind's label",
    read=Join(
        {
            "rules": InBlock("ResearchStuff", RulesRead("ResearchStuff", ("SmallCogBonus",))),
            "labels": Pieces(
                (Same('"_*" + $_.replace($_, "#", "") + $labels[Number2Letter.indexOf($_)]'),), holes={"labels": Strings()},
                anchor=Literal("MultiplierInfo"),
            ),
        },
        record=_record,
    ),
    gives=TinyCogBonusRulesRecord,
    place=Place("Construction"),
)
