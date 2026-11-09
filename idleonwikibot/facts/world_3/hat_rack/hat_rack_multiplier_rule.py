"""The Hat Rack's multiplier on every deposited hat: ``Gallery("HatrackBonusMulti")``.

Every term is the player's: the hats deposited (the page's ``L``), the companion's bonus, the
event shop upgrade owned, the Minehead opponent's bonus and the sushi's, each by the page's
input for it.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

HAT_RACK_MULTIPLIER = rules_fact(
    "hat_rack_multiplier_rule", "Gallery", ("HatrackBonusMulti",),
    "the Hat Rack's multiplier on every deposited hat",
    page_inputs={"HatrackBonusMulti": {
        "L": "Spelunk[46].length",
        "hrCompanion": "Companions(31)",
        "hrEvent": 'Summoning("EventShopOwned",30,0)',
        "hrOpponent": 'Minehead("BonusQTY",21,0)',
        "hrSushi": 'SushiStuff("RoG_BonusQTY",36,0)',
    }},
    place=Place("Hat Rack"),
)
