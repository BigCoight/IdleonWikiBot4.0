"""The caverns Bolaia can study."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.bolaia_studies.bolaia_study import (
    BolaiaStudy,
)
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.never_shown import NeverShown
from idleonwikibot.repos._core.places import Place


class BolaiaStudyRepo(Repository[BolaiaStudy]):
    """``HolesInfo``'s Bolaia caverns with their study texts and values, keyed by the cavern's position. The
    cavern names fix the rows; the text entry is shorter, so the caverns past it have no text."""

    studies = Across(BolaiaStudy, "HolesInfo", position="index", cavern="BolaiaCaverns",
                     description="BolaiaStudyTexts", bonus_per_level="StudyBolaiaBonuses")
    place = Place("The Caverns", "Bolaia Studies")
    never_shown = (NeverShown("cavern", "BRUH", "the game's name for a cavern it has not made"),)
