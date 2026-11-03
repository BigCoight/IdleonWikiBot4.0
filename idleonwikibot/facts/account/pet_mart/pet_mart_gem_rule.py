"""The Pet Mart's daily free gems: ``Stuff2("GemRewardfromPetMart", shopDay)``.

The branch seeds the game's generator with the shop day, draws once, and scales
the draw by the server's ``GemPM_x``, so a day's amount is the same for everyone.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

PET_MART_GEMS = rules_fact(
    "pet_mart_gem_rule", "Stuff2", ("GemRewardfromPetMart",),
    "the Pet Mart's daily free gems by shop day",
    page_inputs={"GemRewardfromPetMart": {"multiplier": "server.GemPM_x"}},
    place=Place("Pet Mart"),
)
