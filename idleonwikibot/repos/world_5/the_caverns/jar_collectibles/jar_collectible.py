"""JarCollectible: each jar collectible with its page."""

from __future__ import annotations

from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_collectible import (
    JarCollectible as JarCollectibleModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible_page_repo import (
    JarCollectiblePageRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible_repo import (
    JarCollectibleRepo,
)


class JarCollectibleRow(JarCollectibleModel, WordsInDescription, KeyedByIndex):
    """A jar collectible with its page."""

    page: Count | None = None


class JarCollectible(Combined[JarCollectibleRow]):
    """Each jar collectible with its page."""

    primary = JarCollectibleRepo
    joins = (Join(JarCollectiblePageRepo, drop=("collectible",)),)
