"""Every repository at Enemies and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.enemies.drop_count import DropCount as DropCount
from idleonwikibot.models.enemies.drop_table import DropTable as DropTable
from idleonwikibot.models.enemies.drop_table_source import (
    DropTableSource as DropTableSource,
)
from idleonwikibot.models.enemies.enemy import Enemy as Enemy
from idleonwikibot.models.enemies.enemy_nav import EnemyNav as EnemyNav
from idleonwikibot.models.enemies.enemy_table import EnemyTable as EnemyTable
from idleonwikibot.models.enemies.giant_monster_chance import (
    GiantMonsterChance as GiantMonsterChance,
)
from idleonwikibot.models.enemies.map_data import MapData as MapData
from idleonwikibot.models.enemies.map_scene import MapScene as MapScene
from idleonwikibot.models.enemies.monster import Monster as Monster
from idleonwikibot.models.enemies.scene_spawn import SceneSpawn as SceneSpawn
from idleonwikibot.models.enemies.tempest_drops import TempestDrops as TempestDrops
from idleonwikibot.repos.enemies.drop_count_facts import DropCountFacts as DropCountFacts
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo as DropTableRepo
from idleonwikibot.repos.enemies.drop_table_source_repo import (
    DropTableSourceRepo as DropTableSourceRepo,
)
from idleonwikibot.repos.enemies.enemy_nav_repo import EnemyNavRepo as EnemyNavRepo
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo as EnemyRepo
from idleonwikibot.repos.enemies.enemy_rules import EnemyRules as EnemyRules
from idleonwikibot.repos.enemies.enemy_rules_facts import (
    EnemyRulesFacts as EnemyRulesFacts,
)
from idleonwikibot.repos.enemies.giant_monster_chance_repo import (
    GiantMonsterChanceRepo as GiantMonsterChanceRepo,
)
from idleonwikibot.repos.enemies.map_scene_repo import MapSceneRepo as MapSceneRepo
from idleonwikibot.repos.enemies.monster_drop_repo import (
    MonsterDropRepo as MonsterDropRepo,
)
from idleonwikibot.repos.enemies.monster_map_repo import MonsterMapRepo as MonsterMapRepo
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo as MonsterRepo
from idleonwikibot.repos.enemies.scene_spawn_facts import (
    SceneSpawnFacts as SceneSpawnFacts,
)
from idleonwikibot.repos.enemies.tempest_drops_facts import (
    TempestDropsFacts as TempestDropsFacts,
)
