"""What a Clamworks upgrade's bonus is, which the game keeps in ``_customBlock_Thingies``.

``ClamBonuses`` is run with ``t`` the upgrade's place on its page and ``i`` the page: the upgrade's
bonus per level times its level (``OptionsListAccount[455 + t]`` on the Pearl page,
``Menagerie[5][t]`` on the Scurgeworks), the other keys being what the Clamworks screen draws
from them: the pearl value, the black pearl value and the number of clams.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

CLAM_VALUE_RULES = rules_fact(
    "clam_value_rules", "Thingies", ("ClamBonuses", "ClamPearlValue", "Clam_BlackPearlValue", "Clam_Mobs"),
    "what a Clamworks upgrade's bonus is, and the pearl values and clam count the screen draws from them",
    place=Place("The Clamworks"),
)
