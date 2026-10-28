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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.rules import BranchRule, ExpressionRule, RuleSet
from idleonwikibot.repos._core.places import Place

#: The companion screen's behaviour.
COMPANIONS = "scripts.ActorEvents_577"


COMPANION_FOOD = Fact(
    name="companion_food",
    at=WHOLE_FILE,
    about="the companion banners' treat prices and the tiers their progress reaches",
    read=RuleSet(
        {
            "cost": BranchRule("RunCodeOfType", "COMP_foodCost"),
            "odds": BranchRule("RunCodeOfType", "COMP_foodtypeOdds"),
            "progress": ExpressionRule(
                "the food tiers' progress",
                (
                    ("1", "==", "Math", ".", "round"),
                    ("OptionsListAccount", '"', ")", "[", "351"),
                    ("getTotalBoxesOpened",),
                ),
                kind="ternary_expression",
                within=Screen(named=COMPANIONS),
            ),
        },
        block="RunCodeOfType",
    ),
    gives=Rules,
    place=Place("Pets"),
)
