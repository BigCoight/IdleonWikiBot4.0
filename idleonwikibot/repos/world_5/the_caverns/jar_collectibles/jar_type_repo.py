"""The jars of the Underground Overgrowth."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_type import JarType
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class JarTypeRepo(Repository[JarType]):
    """``HolesInfo``'s jar texts beside their bar pictures, keyed by the jar's position."""

    jars = Across(JarType, "HolesInfo", position="index", description="JarDescriptions", bar_image="JarBarImages")
    place = Place("The Caverns", "Jar Collectibles")
