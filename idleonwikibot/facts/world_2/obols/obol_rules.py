"""The obols' combining and fragmenting rules, stored to be run.

- **Combining** (the obol upgrade screen, ``scripts.ActorEvents_29``): succeeds
  on ``1 == randomInt(1, Math.round(4 + ID))`` and loses the obols on
  ``1 == randomInt(1 + Math.floor(ID / 2), Math.round(10 + 10*ID))``, ``ID``
  being the obol's own item field; both draws' bounds are stored.
- **Its costs**, ``RunCodeOfTypeXforThingY("ObolRerollCostFrag")`` and
  ``("ObolRerollCostMoney")`` of the obol, per obol combined.
- **Fragmenting**: the fragments an obol breaks into, as the screen writes them,
  ``Math.floor(sellPrice * (1 + AchieveStatus(99) / 100))``, and
  ``AchieveStatus`` itself, which answers an earned achievement's own value.

**Rerolling is not here**: its per-stat roll weights are not located.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.rules import (
    ArgumentRule,
    BranchRule,
    ExpressionRule,
    FunctionRule,
    RuleSet,
)
from idleonwikibot.repos._core.places import Place

#: The success roll, ``1 == randomInt(1, Math.round(4 + ID))``.
SUCCESS = (("1", "==", str.islower, ".", "randomInt", "(", "1", ",", "Math", ".", "round", "(", "4", "+"), (".", "ID"))
#: The loss roll, ``1 == randomInt(1 + Math.floor(ID / 2), ...)``.
LOSS = (("1", "==", str.islower, ".", "randomInt", "(", "1", "+", "Math", ".", "floor", "("), (".", "ID"))
#: The costs' dispatch.
COSTS = "RunCodeOfTypeXforThingY"

OBOL_RULES = Fact(
    name="obol_rules",
    at=WHOLE_FILE,
    about="the chances and costs of combining obols, and the fragments one breaks into",
    read=RuleSet(
        {
            "success_low": ArgumentRule("the success roll", SUCCESS, 0),
            "success_high": ArgumentRule("the success roll", SUCCESS, 1),
            "loss_low": ArgumentRule("the loss roll", LOSS, 0),
            "loss_high": ArgumentRule("the loss roll", LOSS, 1),
            "fragment_cost": BranchRule(COSTS, "ObolRerollCostFrag"),
            "coin_cost": BranchRule(COSTS, "ObolRerollCostMoney"),
            "fragments": ExpressionRule(
                "an obol's fragments",
                (("Math", ".", "floor", "("),
                 ("sellPrice", ")", "*", "(", "1", "+", str.islower, ".", "_customBlock_AchieveStatus", "(", "99")),
            ),
            "achievement": FunctionRule("AchieveStatus"),
        },
        block="Obols",
    ),
    gives=Rules,
    place=Place("Obols"),
)
