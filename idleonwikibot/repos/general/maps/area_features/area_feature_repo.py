"""AreaFeatureRepo: everything the game places in each area, one row per thing."""

from __future__ import annotations

from idleonwikibot.models.general.maps.area_feature import AreaFeature
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.stacked import Stacked
from idleonwikibot.repos.general.maps.area_features.area_boss_repo import AreaBossRepo
from idleonwikibot.repos.general.maps.area_features.area_critter_repo import (
    AreaCritterRepo,
)
from idleonwikibot.repos.general.maps.area_features.area_enemy_repo import AreaEnemyRepo
from idleonwikibot.repos.general.maps.area_features.area_node_repo import AreaNodeRepo
from idleonwikibot.repos.general.maps.area_features.area_npc_repo import AreaNpcRepo
from idleonwikibot.repos.general.maps.area_features.area_portal_repo import AreaPortalRepo
from idleonwikibot.repos.general.maps.area_features.area_spawn_repo import AreaSpawnRepo
from idleonwikibot.repos.general.maps.area_features.area_vendor_repo import AreaVendorRepo
from idleonwikibot.repos.general.maps.area_features.named_area_repo import NamedAreaRepo


class AreaFeatureRepo(Stacked[AreaFeature]):
    """Each area's things, by its map, in this order: the area itself, its enemy, its NPCs, its skilling nodes, its
    world boss, the monsters its code spawns, its critters, its vendor, its portals."""

    place = Place("Maps")

    parts = (NamedAreaRepo, AreaEnemyRepo, AreaNpcRepo, AreaNodeRepo, AreaBossRepo, AreaSpawnRepo, AreaCritterRepo,
             AreaVendorRepo, AreaPortalRepo)
    order = ("map",)
