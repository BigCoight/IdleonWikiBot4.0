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

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    Run,
    find_written,
    function_body,
    text_of,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rule_expressions import branch_rule
from idleonwikibot.facts.rules import Rules
from idleonwikibot.facts.world7.table_rules import (
    function_rule,
    sub_expression,
)


def read_obol_rules(root: Node, source: bytes) -> Record:
    """``{"block", "rules": {...}}``: each rule's expression, as the others.

    Raises:
        FactNotFound: If a rule is not found once.
    """
    success = _bounds(root, source, "the success roll", ("1", "==", str.islower, ".", "randomInt", "(", "1", ",",
                                                          "Math", ".", "round", "(", "4", "+"), (".", "ID"))
    loss = _bounds(root, source, "the loss roll", ("1", "==", str.islower, ".", "randomInt", "(", "1", "+",
                                                    "Math", ".", "floor", "("), (".", "ID"))
    costs = function_body(root, source, "RunCodeOfTypeXforThingY")
    fragments = sub_expression(
        root, source, "an obol's fragments",
        ("Math", ".", "floor", "("),
        ("sellPrice", ")", "*", "(", "1", "+", str.islower, ".", "_customBlock_AchieveStatus", "(", "99"),
    )
    return {
        "block": "Obols",
        "rules": {
            "success_low": _rule(success[0]),
            "success_high": _rule(success[1]),
            "loss_low": _rule(loss[0]),
            "loss_high": _rule(loss[1]),
            "fragment_cost": branch_rule(costs, source, "ObolRerollCostFrag"),
            "coin_cost": branch_rule(costs, source, "ObolRerollCostMoney"),
            "fragments": _rule(fragments),
            "achievement": function_rule(function_body(root, source, "AchieveStatus"), source),
        },
    }


def _rule(expression: str) -> dict[str, object]:
    return {"inputs": [], "statements": [], "expression": expression}


def _bounds(root: Node, source: bytes, what: str, *runs: Run) -> tuple[str, str]:
    """The two bounds of the one ``1 == randomInt(low, high)`` written with ``runs``."""
    found = {
        tuple(text_of(arg, source) for arg in arguments.named_children)
        for test in find_written(root, source, ("binary_expression",), *runs, anchored=True)
        if (drawn := test.child_by_field_name("right")) is not None and drawn.type == "call_expression"
        and (arguments := drawn.child_by_field_name("arguments")) is not None
    }
    if len(found) != 1 or len(next(iter(found))) != 2:
        raise FactNotFound(f"{what}: {len(found)} draws, not one")
    low, high = found.pop()
    return low, high


OBOL_RULES = Fact(
    name="obol_rules",
    at=WHOLE_FILE,
    about="the chances and costs of combining obols, and the fragments one breaks into",
    read=read_obol_rules,
    gives=Rules,
)
