"""The Button's task and requirement by presses made, and each bonus's amount per press.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

BUTTON_RULES = rules_fact(
    "button_rules", "Minehead", ("Button_Task", "Button_REQ", "Button_BonusPerTime"),
    "the Button's task and requirement by presses made, and each bonus's amount per press",
    place=Place("The Button"),
)
