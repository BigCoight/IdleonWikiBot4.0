"""Each jar collectible's page, from the jar's collectible roll."""

from __future__ import annotations

from idleonwikibot.models.world5.hole.jar_collectible_page import JarCollectiblePage
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.world5.hole.jar_collectible_repo import JarCollectibleRepo

FACT = "jar_collectible_pages"


class JarCollectiblePageRepo(Repository[JarCollectiblePage]):
    """One row per collectible of `JarCollectibleRepo`, keyed by its place in the list."""

    sections = (FACTS,)
    category = "Worlds/5/Hole"

    collectibles: JarCollectibleRepo

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for one in self.collectibles.as_list:
            index = int(one.index)
            self.add(str(index), JarCollectiblePage(collectible=index, page=1 if index < found["first"] else 2))
