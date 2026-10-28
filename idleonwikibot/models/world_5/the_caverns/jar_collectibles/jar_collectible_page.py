"""Which page of the jar collectibles screen a collectible is on."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class JarCollectiblePage(Model):
    """One collectible's page: 1 for the first panel, 2 for the one unlocked later.

    A collectible is on the first page when its place in the game's list is
    below the first page's size (`facts.world_5.the_caverns.jar_collectibles.jar_collectible_pages`); a jar
    gives one of the second page's only once that panel is unlocked.
    """

    collectible: Count
    page: Count

    def render(self) -> str:
        return f"collectible {self.collectible}: page {self.page}"
