"""Every repository at Maps and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.general.maps.map import Map as Map
from idleonwikibot.models.general.maps.map_character_lock import (
    MapCharacterLock as MapCharacterLock,
)
from idleonwikibot.models.general.maps.map_exit import MapExit as MapExit
from idleonwikibot.models.general.maps.map_info import MapInfo as MapInfo
from idleonwikibot.models.general.maps.map_layout import MapLayout as MapLayout
from idleonwikibot.models.general.maps.map_name import MapName as MapName
from idleonwikibot.models.general.maps.scene_monster import SceneMonster as SceneMonster
from idleonwikibot.models.general.maps.scene_monster import ScenePicture as ScenePicture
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
from idleonwikibot.repos.general.maps.scene_monster_repo import (
    SceneMonsterRepo as SceneMonsterRepo,
)
from idleonwikibot.repos.general.maps.scene_picture_repo import (
    ScenePictureRepo as ScenePictureRepo,
)
