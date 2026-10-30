"""The caverns Bolaia can study."""

from __future__ import annotations

from idleonwikibot.core.text import nth
from idleonwikibot.models._core.plain_values import number_or_none
from idleonwikibot.models.world_5.the_caverns.bolaia_studies.bolaia_study import (
    BolaiaStudy,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

#: The caverns' names, the study bonus texts, and the value per study level.
CAVERNS, TEXTS, VALUES = section_indexes("HolesInfo", "BolaiaCaverns", "BolaiaStudyTexts", "StudyBolaiaBonuses")

#: The name the game gives a cavern it has not made.
UNMADE = "BRUH"


class BolaiaStudyRepo(Repository[BolaiaStudy]):
    """`HolesInfo[68..70]`, keyed by the cavern's position.

    The cavern names fix the rows. A cavern named ``BRUH`` is kept in the
    ordered view, where its position still counts, and out of the keyed one.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "Bolaia Studies")

    def build(self) -> None:
        found = entries(self, CAVERNS, TEXTS, VALUES)
        if found is None:
            return
        caverns, texts, values = found
        for index, cavern in enumerate(caverns):
            try:
                study = BolaiaStudy(
                    index=index,
                    cavern=cavern,
                    description=nth(texts, index),
                    bonus_per_level=number_or_none(nth(values, index)),
                )
            except ValueError as error:
                self.version.problem(f"HolesInfo[{CAVERNS}][{index}]: {error}")
                continue
            self.add(str(index), study)

    def is_placeholder(self, key: str, value: BolaiaStudy) -> bool:
        """Recognised from the cavern's name: the key is a position."""
        return str(value.cavern) == UNMADE
