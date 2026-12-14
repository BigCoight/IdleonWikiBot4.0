"""A divine's minor link bonus for one character (``DivMinorBonus``, kept in ``_customBlock_Divinity``)::

    max(1, Big P) * (1 + Coral Kid upgrade 4 / 100) * Divinity level / (60 + Divinity level) * god's minor bonus

The page sets the Divinity level and the Coral Kid upgrade's bonus; Big P and the god's minor bonus are
page inputs too, so the factor the upgrade and the level give stands alone at one each. The rule reads the
character it is run for from the save (``character``); the page's character is the one playing, the rule's
first arm.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

MINOR_LINK_RULES = rules_fact(
    "minor_link_rules", "Divinity", ("DivMinorBonus",),
    "a divine's minor link bonus for one character, by its Divinity level",
    page_inputs={"DivMinorBonus": {
        "character": "GetPlayersUsernames.indexOf(UserInfo[0])",
        "divinityLevel": "Lv0[14]",
        "coralKidUpgrade": 'Thingies("CoralKidUpgBonus",3,0)',
        "bigP": "DNSM.h.AlchBubbles.h.Y2ACTIVE",
        "godMinor": "CustomLists.h.GodsInfo[CustomLists.h.GodsInfo[i][13]][3]",
    }},
    place=Place("Divinity"),
)
