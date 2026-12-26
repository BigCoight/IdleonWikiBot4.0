"""Whether a character has a god's link bonus, and what its minor bonus gives (``Bonus_MAJOR``, ``Bonus_Minor``).

Each rule takes a character and a bonus index (``GodsInfo``'s column 13 says which god grants it). Besides
the god the character is linked to, each reads every source that gives a god's bonus without a link: those
answered by a call or a purchase are the page's inputs, and only the builds that have one read it. The god
the volcano links and the Polytheism talent's level are the save's. ``Bonus_Minor`` run for character -1
sums every character's.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

MAJOR, MINOR = "Bonus_MAJOR", "Bonus_Minor"

#: The sources a call or a purchase answers, as both rules read them.
SOURCES = {
    "companion": "Companions(0)",
    "pocket": 'Holes("PocketDivOwned",s,0)',
    "researchSquare": 'ResearchStuff("Grid_Bonus",173,0)',
    "gemShopLink": "GemItemsPurchased[9]",
}

DIVINITY_LINK_RULES = rules_fact(
    "divinity_link_rules", "Divinity", (MAJOR, MINOR),
    "whether a character has a god's link bonus, from its link and from the sources that need none",
    page_inputs={MAJOR: {"screen": 'PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577")'}},
    optional_inputs={MAJOR: SOURCES, MINOR: SOURCES},
    place=Place("Divinity"),
)
