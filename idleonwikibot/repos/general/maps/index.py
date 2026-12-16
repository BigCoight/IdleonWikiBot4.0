"""Every repository at Maps and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.rule_price import RulePick as RulePick
from idleonwikibot.models.general.maps.area_feature import AreaFeature as AreaFeature
from idleonwikibot.models.general.maps.map import Map as Map
from idleonwikibot.models.general.maps.map_character_lock import (
    MapCharacterLock as MapCharacterLock,
)
from idleonwikibot.models.general.maps.map_exit import MapExit as MapExit
from idleonwikibot.models.general.maps.map_info import MapInfo as MapInfo
from idleonwikibot.models.general.maps.map_layout import MapLayout as MapLayout
from idleonwikibot.models.general.maps.map_name import MapName as MapName
from idleonwikibot.models.general.maps.map_station import MapStation as MapStation
from idleonwikibot.models.general.maps.scene_monster import SceneMonster as SceneMonster
from idleonwikibot.models.general.maps.scene_monster import ScenePicture as ScenePicture
from idleonwikibot.repos.general.maps.area_features.area_boss_repo import (
    AreaBossRepo as AreaBossRepo,
)
from idleonwikibot.repos.general.maps.area_features.area_critter_repo import (
    AreaCritterRepo as AreaCritterRepo,
)
from idleonwikibot.repos.general.maps.area_features.area_enemy_repo import (
    AreaEnemyRepo as AreaEnemyRepo,
)
from idleonwikibot.repos.general.maps.area_features.area_feature_repo import (
    AreaFeatureRepo as AreaFeatureRepo,
)
from idleonwikibot.repos.general.maps.area_features.area_node_repo import (
    AreaNodeRepo as AreaNodeRepo,
)
from idleonwikibot.repos.general.maps.area_features.area_npc_repo import (
    AreaNpcRepo as AreaNpcRepo,
)
from idleonwikibot.repos.general.maps.area_features.area_portal_repo import (
    AreaPortalRepo as AreaPortalRepo,
)
from idleonwikibot.repos.general.maps.area_features.area_spawn_repo import (
    AreaSpawnRepo as AreaSpawnRepo,
)
from idleonwikibot.repos.general.maps.area_features.area_vendor_repo import (
    AreaVendorRepo as AreaVendorRepo,
)
from idleonwikibot.repos.general.maps.area_features.named_area_repo import (
    NamedAreaRepo as NamedAreaRepo,
)
from idleonwikibot.repos.general.maps.map_character_lock_repo import (
    MapCharacterLockRepo as MapCharacterLockRepo,
)
from idleonwikibot.repos.general.maps.map_exit_repo import MapExitRepo as MapExitRepo
from idleonwikibot.repos.general.maps.map_layout_repo import (
    MapLayoutRepo as MapLayoutRepo,
)
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo as MapNameRepo
from idleonwikibot.repos.general.maps.map_portal_repo import (
    MapPortalRepo as MapPortalRepo,
)
from idleonwikibot.repos.general.maps.map_repo import MapRepo as MapRepo
from idleonwikibot.repos.general.maps.map_station_repo import (
    MapStationRepo as MapStationRepo,
)
from idleonwikibot.repos.general.maps.portal_animation_repo import (
    PortalAnimationRepo as PortalAnimationRepo,
)
from idleonwikibot.repos.general.maps.scene_monster_repo import (
    SceneMonsterRepo as SceneMonsterRepo,
)
from idleonwikibot.repos.general.maps.scene_picture_repo import (
    ScenePictureRepo as ScenePictureRepo,
)
