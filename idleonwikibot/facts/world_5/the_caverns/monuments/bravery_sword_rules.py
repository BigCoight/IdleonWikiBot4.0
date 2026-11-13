"""The Bravery monument's sword damage, which the game keeps in ``_customBlock_Holes``::

    Bravery_MaxDMG  (25 + 10 * floor(hours / 6) * schematic) * (1 + measurement / 100)
                    * (1 + reroll schematic * rethrows left / 100) * (1 + 10 * one-hit KOs / 100)
    Bravery_MinDMG  3 + floor(hours / 6) * schematic + Bolaia study 3 / 100 * Bravery_MaxDMG

Each is stored as the bundle writes it; the page's calculator sets every term the player holds: the
hours at the monument, each schematic's bonus, the measurement's, the Bolaia study's, the rethrows left in
a story and the one-hit KOs counted in its last sword's bonus, and the most damage (``Bravery_MaxDMG``) the
least reads.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

#: The monument's AFK hours and the "The Story Changes Over Time..." schematic, which both rules read.
_STORY = {"braveryHours": "Holes[14][0]", "storySchematic": 'Holes("B_UPG",24,1)'}
#: The story's screen behaviour, which holds the rethrows left and the one-hit KOs counted.
_STORY_SCREEN = 'PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670")._GenINFO'

BRAVERY_SWORD_RULES = rules_fact(
    "bravery_sword_rules", "Holes", ("Bravery_MaxDMG", "Bravery_MinDMG"),
    "the Bravery monument's sword damage, its least and its most",
    page_inputs={
        "Bravery_MaxDMG": {
            **_STORY,
            "swordMeasurement": 'Holes("MeasurementBonusTOTAL",1,0)',
            "rerollKeeper": 'Holes("B_UPG",40,10)',
            "rethrowsLeft": f"{_STORY_SCREEN}[89]",
            "oneHitKOs": f"{_STORY_SCREEN}[127]",
        },
        "Bravery_MinDMG": {
            **_STORY,
            "bolaiaStudy": 'Holes("StudyBolaiaBonuses",3,0)',
            "braveryMax": 'Holes("Bravery_MaxDMG",0,0)',
        },
    },
    place=Place("The Caverns", "Monuments"),
)

#: A schematic's bonus by whether it is bought (``B_UPG``), as the sword's damage reads two of them.
BRAVERY_SCHEMATICS = rules_fact(
    "bravery_schematics", "Holes", ("B_UPG",),
    "a schematic's bonus by whether it is bought",
    page_inputs={"B_UPG": {"owned": "Holes[13][t]"}},
    place=Place("The Caverns", "Monuments"),
)

#: Bolaia study 3's bonus by its level (``StudyBolaiaBonuses``, kept in ``_customBlock_Holes2``), which
#: the sword's least damage reads.
BRAVERY_STUDY = rules_fact(
    "bravery_study", "Holes2", ("StudyBolaiaBonuses",),
    "a Bolaia study's bonus by its level",
    page_inputs={"StudyBolaiaBonuses": {"L": "Holes[26][t]"}},
    place=Place("The Caverns", "Monuments"),
)
