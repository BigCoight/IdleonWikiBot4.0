"""The collectibles a jar can hold."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_collectible import (
    JarCollectible,
)
from idleonwikibot.overrides.constants.world_5.the_caverns import JAR_COLLECTIBLE_FIELDS
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

COLLECTIBLES = section_index("HolesInfo", "JarCollectibleBonus")

#: A collectible's fields are ``|``-separated, four of them.
DELIMITER = "|"


class JarCollectibleRepo(Repository[JarCollectible]):
    """`HolesInfo[67]`, keyed by the collectible's position.

    A collectible of any other width than four fields is reported and left out,
    for the reason `JusticeCaseRepo` gives.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "Jar Collectibles")
    row_path = (COLLECTIBLES, DELIMITER)

    def build(self) -> None:
        found = entries(self, COLLECTIBLES)
        if found is None:
            return
        for index, raw in enumerate(found[0]):
            fields = str(raw).split(DELIMITER)
            if len(fields) != JAR_COLLECTIBLE_FIELDS:
                self.version.problem(
                    f"HolesInfo[{COLLECTIBLES}][{index}] has {len(fields)} fields, "
                    f"not {JAR_COLLECTIBLE_FIELDS}"
                )
                continue
            try:
                collectible = JarCollectible.from_row(fields, index=index)
            except ValueError as error:
                self.version.problem(f"HolesInfo[{COLLECTIBLES}][{index}]: {error}")
                continue
            self.add(str(index), collectible)
