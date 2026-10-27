"""JarCollectible: each jar collectible with its page."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_collectible import (
    JarCollectible as JarCollectibleModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible_page_repo import (
    JarCollectiblePageRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible_repo import (
    JarCollectibleRepo,
)


class JarCollectible(Combined[JarCollectibleModel]):
    """Each jar collectible with its page."""

    primary = JarCollectibleRepo
    joins = (Join(JarCollectiblePageRepo, drop=("collectible",)),)
