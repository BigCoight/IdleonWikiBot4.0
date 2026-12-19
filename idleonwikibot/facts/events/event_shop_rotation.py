"""Which event shop upgrades the shop sells, where the game computes its lineup.

The event screen pushes its shop's lineup into ``_GenINFO[38]``: a list in the code up to 1.26
(``"10 7 53 30 …".split(" ")``), and from 1.27 the branch ``EventShop_Rotation`` of
``_customBlock_RunCodeOfType``::

    _GenINFO.push(("" + RunCodeOfType("EventShop_Rotation")).split(","))
    "EventShop_Rotation" == e: return "3,25,41,68,38,42,69,70,71,46,47,72"

The branch is kept as a rule, so the lineup is what the branch returns in its build.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.core.logic.rule_environment import Environment
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.repos._core.places import Place

#: The branch that names the lineup, and what separates its upgrades.
ROTATION, SEPARATOR = "EventShop_Rotation", ","

EVENT_SHOP_ROTATION = rules_fact(
    "event_shop_rotation", "RunCodeOfType", (ROTATION,),
    "which event shop upgrades the shop sells, where the code names its lineup by a branch",
    place=Place("Events"),
)


def rotated_lineup(rule: GameRule, environment: Environment | None = None) -> list[int]:
    """The upgrades ``rule`` (``EventShop_Rotation``) returns, in order, run in ``environment`` where one is given.

    Raises:
        RuleRefused: If the branch reads a term the run cannot answer, or returns no text.
        ValueError: If an entry is not a whole number.
    """
    listed = rule.text(environment)
    return [int(one) for one in listed.split(SEPARATOR) if one]

