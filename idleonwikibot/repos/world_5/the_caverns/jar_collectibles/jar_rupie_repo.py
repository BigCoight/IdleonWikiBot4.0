"""Which jar gives each rupie (``JarRupieTypeGiven``), until a fact reads the rule's branches."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_rupie import JarRupie
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: Each rupie, its jar, and the held rupie and count it needs first, in the order the game tests them.
RUPIES = pending(
    ((0, 0, None), (1, 0, (0, 100)), (2, 0, (1, 1000)), (3, 3, None), (4, 3, (3, 10000)), (5, 3, (4, 500000)),
     (6, 6, None), (7, 6, (6, 6000000)), (8, 6, (7, 50000000)), (10, 5, None), (11, 8, None), (9, 9, None)),
    why="fact: JarRupieTypeGiven's branches, each rupie's jar and the held rupie it needs first",
)


class JarRupieRepo(Repository[JarRupie]):
    """One row per rupie, in the order the game tests them."""

    sections = ()
    place = Place("The Caverns", "Jar Collectibles", plumbing=True)
    source = "hand"

    def build(self) -> None:
        for rupie, jar, needs in RUPIES:
            self.add(str(rupie), JarRupie(rupie=rupie, jar=jar, needs=None if needs is None else list(needs)))
