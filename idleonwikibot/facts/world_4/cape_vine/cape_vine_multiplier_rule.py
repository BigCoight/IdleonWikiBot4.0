"""The Cape Vine's multiplier on a deposited cape: ``Gallery("CapevineBonusMulti", slot)``.

Every term is the player's: the capes deposited (the page's ``L``), the companion's bonus and the
golden vines owned, each by the page's input for it; a cape on a golden vine takes the whole
multiplier, any other a share of it.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

CAPE_VINE_MULTIPLIER = rules_fact(
    "cape_vine_multiplier_rule", "Gallery", ("CapevineBonusMulti",),
    "the Cape Vine's multiplier on a deposited cape",
    page_inputs={"CapevineBonusMulti": {
        "L": "Spelunk[54].length",
        "cvCompanion": "Companions(105)",
        "cvGolden": 'Stuff2("GoldCapeVinesOwned",0,0)',
    }},
    place=Place("Cape Vine"),
)
