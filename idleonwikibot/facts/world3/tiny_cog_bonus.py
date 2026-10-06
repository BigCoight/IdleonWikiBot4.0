"""What a Tiny Cog gives, by its kind and tier, and what the board calls each kind.

The board writes a Tiny Cog's bonus as::

    NotateNumber(1 + ResearchStuff("SmallCogBonus", kind, tier) / 100) +
        ["x_Total_Flaggy_Rate", "x_Total_Build_Rate", "x_Total_Construction_XP_"][kind]

with the kind its letter's place in ``Number2Letter`` and the tier its digit
(0 for T1). The record holds the ``SmallCogBonus`` branch, to run, and the
three labels, each kind's.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rule_expressions import branch_rule
from idleonwikibot.facts.rules import Rules
from idleonwikibot.facts.world7.table_rules import function_body

LABELS = re.compile(
    r'_customBlock_ResearchStuff\("SmallCogBonus",.{0,400}?"MultiplierInfo"\),"#",""\)\+'
    r'\[((?:"\w+",?)+)\]\[\w+\.engine\.getGameAttribute\("Number2Letter"\)\.indexOf',
    re.S,
)


def read_tiny_cog_bonus(root: Node, source: bytes) -> Record:
    """``{"block": "ResearchStuff", "rules": {"SmallCogBonus": ...}, "labels": [...]}``.

    Raises:
        FactNotFound: If the branch is missing or the labels are not written once.
    """
    labels = {m.group(1) for m in LABELS.finditer(source.decode("utf-8", "replace"))}
    if len(labels) != 1:
        raise FactNotFound(f"the Tiny Cogs' labels are written {len(labels)} ways, not one")
    rule = branch_rule(function_body(root, source, "ResearchStuff"), source, "SmallCogBonus")
    return {
        "block": "ResearchStuff",
        "rules": {"SmallCogBonus": rule},
        "labels": [one.strip('"').replace("_", " ").strip() for one in labels.pop().split(",")],
    }


class TinyCogBonusRulesRecord(Rules):
    """The ``tiny_cog_bonus`` record: its rules, and what it holds beside them."""

    labels: list[str]


TINY_COG_BONUS = Fact(
    name="tiny_cog_bonus",
    at=WHOLE_FILE,
    about="a Tiny Cog's bonus by its kind and tier, and each kind's label",
    read=read_tiny_cog_bonus,
    gives=TinyCogBonusRulesRecord,
)
