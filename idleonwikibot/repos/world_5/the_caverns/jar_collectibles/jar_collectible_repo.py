"""The collectibles a jar can hold."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_collectible import (
    JarCollectible,
)
from idleonwikibot.repos._core.across import Split
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place


class JarCollectibleRepo(Repository[JarCollectible]):
    """``HolesInfo``'s ``JarCollectibleBonus``, one ``NAME|value|Filler|text`` string each, keyed by the
    collectible's position."""

    collectibles = Split(JarCollectible, "HolesInfo", "JarCollectibleBonus", mark="|", position="index")
    place = Place("The Caverns", "Jar Collectibles")
    row_path = (section_index("HolesInfo", "JarCollectibleBonus"), "|")
