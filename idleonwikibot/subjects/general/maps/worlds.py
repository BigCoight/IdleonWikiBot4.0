"""``Module:Worlds/data.json``: what the game places in each area, drawn by ``Module:Worlds``.

- **areas** (`AreaFeatureRepo`): one row per thing in an area, keyed ``map:kind:id`` (``row``), in
  the maps' order: the area itself, then its enemy, NPCs, skilling nodes (each with the item it
  yields), world boss, the monsters its code spawns, critters, vendor and portals. Each row names the
  heading the Worlds page gives its world (``section``); a portal into another world names that
  world's (``leadsTo``).
- **stations** (`MapStationRepo`, `StationPicture`): what a player clicks on each map: its name from
  its click, its NPC where it is one's (an NPC row's ``id`` is its picture), and the wiki file holding
  its sprite. ``Module:Worlds`` draws each map's beside its features.
- **portals** (`PortalAnimationRepo`, `PortalPicture`): each exit's portal picture by the exit
  (``row``, ``map:exit``): the wiki file holding the animation the game draws that portal with.

Worship totems are ``Module:Worship``'s, which ``Module:Worlds`` reads by area.

Every name, link and picture the wiki gives a row beyond the game's is the wiki's own
(``Module:Worlds/names.json``): the bot publishes none.
"""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.world_stations import PortalPicture, StationPicture
from idleonwikibot.core.wiki.world_titles import world_section
from idleonwikibot.models.general.maps.area_feature import AreaFeature
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.area_features.area_feature_repo import (
    AreaFeatureRepo,
)
from idleonwikibot.repos.general.maps.map_station_repo import MapStationRepo
from idleonwikibot.repos.general.maps.portal_animation_repo import PortalAnimationRepo


class WorldsFeature(Shown[AreaFeature]):
    """A thing in an area as the Worlds page places it: its row's key, its world's heading and, for a
    portal into another world, that world's."""

    row: str
    section: str
    leads_to: str = ""

    @classmethod
    def of(cls, one: AreaFeature, source: Source, **given: object) -> Self:
        into = one.kind == "portal" and not one.side_room
        return super().of(one, source, row=one.key, section=world_section(one.world), leads_to=world_section(one.name) if into else "")


class Worlds(Subject):
    """``Module:Worlds/data.json``'s tables, data only: ``Module:Worlds`` lays them out."""

    place = Place("Maps")

    areas = Table(AreaFeatureRepo, key="row", row=WorldsFeature, order="map", notes=False)
    stations = Table(MapStationRepo, key="picture", row=StationPicture, order="map", notes=False)
    portals = Table(PortalAnimationRepo, key="row", row=PortalPicture, where="picked", notes=False)
