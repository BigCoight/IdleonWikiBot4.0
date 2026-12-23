"""Every repository at Rift and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.rule_price import RuleValue as RuleValue
from idleonwikibot.models.world_4.rift.celestial_skull import (
    CelestialSkull as CelestialSkull,
)
from idleonwikibot.models.world_4.rift.celestial_skull import (
    CelestialSkullBonus as CelestialSkullBonus,
)
from idleonwikibot.models.world_4.rift.celestial_skull import (
    CelestialSkullFormulas as CelestialSkullFormulas,
)
from idleonwikibot.models.world_4.rift.rift_construct_mastery import (
    RiftConstructMastery as RiftConstructMastery,
)
from idleonwikibot.models.world_4.rift.rift_level import (
    RiftBonusDetail as RiftBonusDetail,
)
from idleonwikibot.models.world_4.rift.rift_level import RiftLevel as RiftLevel
from idleonwikibot.models.world_4.rift.rift_monster import RiftMonster as RiftMonster
from idleonwikibot.models.world_4.rift.rift_task import RiftTask as RiftTask
from idleonwikibot.models.world_4.rift.skill_mastery.rift_skill_mastery import (
    RiftSkillMastery as RiftSkillMastery,
)
from idleonwikibot.repos.world_4.rift.celestial_skull_bonus_repo import (
    CelestialSkullBonusRepo as CelestialSkullBonusRepo,
)
from idleonwikibot.repos.world_4.rift.celestial_skull_repos import (
    CelestialSkullCalculatorRepo as CelestialSkullCalculatorRepo,
)
from idleonwikibot.repos.world_4.rift.celestial_skull_repos import (
    CelestialSkullFindsRepo as CelestialSkullFindsRepo,
)
from idleonwikibot.repos.world_4.rift.celestial_skull_repos import (
    CelestialSkullKillsRepo as CelestialSkullKillsRepo,
)
from idleonwikibot.repos.world_4.rift.celestial_skull_repos import (
    CelestialSkullOddsRepo as CelestialSkullOddsRepo,
)
from idleonwikibot.repos.world_4.rift.celestial_skull_repos import (
    CelestialSkullRepo as CelestialSkullRepo,
)
from idleonwikibot.repos.world_4.rift.celestial_skull_repos import (
    CelestialSkullTaskRepo as CelestialSkullTaskRepo,
)
from idleonwikibot.repos.world_4.rift.rift_bonus import RiftBonus as RiftBonus
from idleonwikibot.repos.world_4.rift.rift_bonus_repo import (
    RiftBonusRepo as RiftBonusRepo,
)
from idleonwikibot.repos.world_4.rift.rift_construct_mastery_facts import (
    RiftConstructMasteryFacts as RiftConstructMasteryFacts,
)
from idleonwikibot.repos.world_4.rift.rift_level_repo import (
    RiftBonusDetailRepo as RiftBonusDetailRepo,
)
from idleonwikibot.repos.world_4.rift.rift_level_repo import (
    RiftLevelRepo as RiftLevelRepo,
)
from idleonwikibot.repos.world_4.rift.rift_monster_repo import (
    RiftMonsterRepo as RiftMonsterRepo,
)
from idleonwikibot.repos.world_4.rift.rift_task_repo import RiftTaskRepo as RiftTaskRepo
from idleonwikibot.repos.world_4.rift.skill_mastery.rift_skill_mastery_facts import (
    RiftSkillMasteryFacts as RiftSkillMasteryFacts,
)
