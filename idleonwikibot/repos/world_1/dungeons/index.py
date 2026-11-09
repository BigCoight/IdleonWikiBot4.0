"""Every repository at Dungeons and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.world_1.dungeons.dungeon_currency_multiplier import (
    DungeonCurrencyMultiplier as DungeonCurrencyMultiplier,
)
from idleonwikibot.models.world_1.dungeons.dungeon_enemy import (
    DungeonEnemy as DungeonEnemy,
)
from idleonwikibot.models.world_1.dungeons.dungeon_enhancement import (
    DungeonEnhancement as DungeonEnhancement,
)
from idleonwikibot.models.world_1.dungeons.dungeon_job import DungeonJob as DungeonJob
from idleonwikibot.models.world_1.dungeons.dungeon_kill import DungeonKill as DungeonKill
from idleonwikibot.models.world_1.dungeons.dungeon_party_drop import (
    DungeonPartyDrop as DungeonPartyDrop,
)
from idleonwikibot.models.world_1.dungeons.dungeon_rank import DungeonRank as DungeonRank
from idleonwikibot.models.world_1.dungeons.dungeon_room import DungeonRoom as DungeonRoom
from idleonwikibot.models.world_1.dungeons.dungeon_rules import (
    DungeonRules as DungeonRules,
)
from idleonwikibot.models.world_1.dungeons.dungeon_trait import (
    DungeonTraitSet as DungeonTraitSet,
)
from idleonwikibot.models.world_1.dungeons.flurbo_shop.dungeon_flurbo_shop import (
    DungeonFlurboShop as DungeonFlurboShop,
)
from idleonwikibot.models.world_1.dungeons.frog_cauldron_stage import (
    FrogCauldronStage as FrogCauldronStage,
)
from idleonwikibot.models.world_1.dungeons.frog_chop_summon import (
    FrogChopSummon as FrogChopSummon,
)
from idleonwikibot.models.world_1.dungeons.frog_part import FrogPart as FrogPart
from idleonwikibot.models.world_1.dungeons.keychains.dungeon_keychain_bonuses import (
    DungeonKeychainBonuses as DungeonKeychainBonuses,
)
from idleonwikibot.models.world_1.dungeons.passive_stats.dungeon_passive import (
    DungeonPassiveSet as DungeonPassiveSet,
)
from idleonwikibot.models.world_1.dungeons.rng_items.dungeon_item import (
    DungeonItem as DungeonItem,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_currency_multiplier_repo import (
    DungeonCurrencyMultiplierRepo as DungeonCurrencyMultiplierRepo,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_enemy_repo import (
    DungeonEnemyRepo as DungeonEnemyRepo,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_enhancement_repo import (
    DungeonEnhancementRepo as DungeonEnhancementRepo,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_job_repo import (
    DungeonJobRepo as DungeonJobRepo,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_kill_facts import (
    DungeonKillFacts as DungeonKillFacts,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_party_drop_facts import (
    DungeonPartyDropFacts as DungeonPartyDropFacts,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_rank_facts import (
    DungeonRankFacts as DungeonRankFacts,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_room_repo import (
    DungeonRoomRepo as DungeonRoomRepo,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_rules_repo import (
    DungeonRulesRepo as DungeonRulesRepo,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_trait_repo import (
    DungeonTraitRepo as DungeonTraitRepo,
)
from idleonwikibot.repos.world_1.dungeons.flurbo_shop.dungeon_flurbo_shop_repo import (
    DungeonFlurboShopRepo as DungeonFlurboShopRepo,
)
from idleonwikibot.repos.world_1.dungeons.frog_cauldron_stage_facts import (
    FrogCauldronStageFacts as FrogCauldronStageFacts,
)
from idleonwikibot.repos.world_1.dungeons.frog_chop_summon_facts import (
    FrogChopSummonFacts as FrogChopSummonFacts,
)
from idleonwikibot.repos.world_1.dungeons.frog_part_facts import (
    FrogPartFacts as FrogPartFacts,
)
from idleonwikibot.repos.world_1.dungeons.keychains.dungeon_keychain_bonus_repo import (
    DungeonKeychainBonusRepo as DungeonKeychainBonusRepo,
)
from idleonwikibot.repos.world_1.dungeons.passive_stats.dungeon_passive_repo import (
    DungeonPassiveRepo as DungeonPassiveRepo,
)
from idleonwikibot.repos.world_1.dungeons.rng_items.dungeon_item_repo import (
    DungeonItemRepo as DungeonItemRepo,
)
