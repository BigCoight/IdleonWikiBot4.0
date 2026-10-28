"""Each jar collectible's page, from the jar's collectible roll."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.jar_collectibles.jar_collectible_pages import (
    JAR_COLLECTIBLE_PAGES,
)
from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_collectible_page import (
    JarCollectiblePage,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible_repo import (
    JarCollectibleRepo,
)


class JarCollectiblePageRepo(Repository[JarCollectiblePage]):
    """One row per collectible of `JarCollectibleRepo`, keyed by its place in the list."""
    place = Place("The Caverns", "Jar Collectibles", plumbing=True)

    collectibles: JarCollectibleRepo

    def build(self) -> None:
        found = self.fact(JAR_COLLECTIBLE_PAGES)
        if found is None:
            return
        for one in self.collectibles.as_list:
            index = int(one.index)
            self.add(str(index), JarCollectiblePage(collectible=index, page=1 if index < found.first else 2))
