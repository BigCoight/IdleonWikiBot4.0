"""The companion banners' food tiers: what a treat costs, and what reaches each tier.

Three rules, stored to be run:

- ``cost`` and ``odds``, ``RunCodeOfType("COMP_foodCost")`` and
  ``("COMP_foodtypeOdds")``: a treat's price and, for Legacy, its tier's
  multiplier, by the banner (``OptionsListAccount[351]``, 1 for Legacy) and
  the tier the companion screen holds (``_GenINFO[160]`` for Legacy,
  ``[194]`` for the other banner);
- ``progress``, the companion screen's trigger ``"e"``: sets Legacy's tier from
  the boxes opened (``getTotalBoxesOpened()``) and each banner's goal,
  ``_GenINFO[159]`` -- the treats that guarantee the other banner's pull.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import behaviour_prototype, function_body
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.rule_expressions import branch_rule
from idleonwikibot.facts.rules import Rules
from idleonwikibot.facts.world7.table_rules import sub_expression

#: The companion screen's behaviour.
COMPANIONS = "scripts.ActorEvents_577"


def read_companion_food(root: Node, source: bytes) -> Record:
    """``{"block", "rules": {"cost", "odds", "progress"}}``.

    Raises:
        FactNotFound: If a rule is not found once.
    """
    block = function_body(root, source, "RunCodeOfType")
    progress = sub_expression(
        behaviour_prototype(root, source, COMPANIONS), source, "the food tiers' progress",
        ("1", "==", "Math", ".", "round"), ("OptionsListAccount", '"', ")", "[", "351"), ("getTotalBoxesOpened",),
        kind="ternary_expression",
    )
    return {
        "block": "RunCodeOfType",
        "rules": {
            "cost": branch_rule(block, source, "COMP_foodCost"),
            "odds": branch_rule(block, source, "COMP_foodtypeOdds"),
            "progress": {"inputs": [], "statements": [], "expression": progress},
        },
    }


COMPANION_FOOD = Fact(
    name="companion_food",
    at=WHOLE_FILE,
    about="the companion banners' treat prices and the tiers their progress reaches",
    read=read_companion_food,
    gives=Rules,
)
