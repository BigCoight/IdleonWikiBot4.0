"""The jars of the Underground Overgrowth."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import whole_of
from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_type import JarType
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

#: What each jar holds, and its production bar's picture number.
DESCRIPTIONS, BAR_IMAGES = section_indexes("HolesInfo", "JarDescriptions", "JarBarImages")


class JarTypeRepo(Repository[JarType]):
    """`HolesInfo[65]` and `[66]`, keyed by the jar's position.

    A jar the picture list does not reach is reported and left out.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "Jar Collectibles")

    def build(self) -> None:
        found = entries(self, DESCRIPTIONS, BAR_IMAGES)
        if found is None:
            return
        descriptions, bars = found
        for index, text in enumerate(descriptions):
            try:
                jar = JarType(index=index, description=text, bar_image=whole_of(bars[index]))
            except (ValueError, IndexError) as error:
                self.version.problem(f"HolesInfo[{DESCRIPTIONS}][{index}]: {error}")
                continue
            self.add(str(index), jar)
