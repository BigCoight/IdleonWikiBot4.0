"""The animation each map's portal is drawn with, by the game's portal rule run for its map and ID."""

from __future__ import annotations

from idleonwikibot.facts.general.maps.portal_animation import PORTAL_ANIMATION
from idleonwikibot.repos._core.declared import Picked, PickedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_exit_repo import MapExitRepo


class PortalAnimationRepo(PickedRepo):
    """One row per exit with a portal, keyed as the exit (``map:exit``): the animation it is drawn with."""

    place = Place("Maps", plumbing=True)
    picked = Picked(PORTAL_ANIMATION, "animation", over=MapExitRepo,
                    terms=(("CurrentMap", "map"), ("this._PortalID", "portal")), method="setAnimation")
