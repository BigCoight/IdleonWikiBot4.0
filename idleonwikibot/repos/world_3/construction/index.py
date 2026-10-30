"""Every repository at Construction and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.world_3.construction.basic_cog import (
    BasicCogBody as BasicCogBody,
)
from idleonwikibot.models.world_3.construction.basic_cog import (
    BasicCogTier as BasicCogTier,
)
from idleonwikibot.models.world_3.construction.boost_cog_tier import (
    BoostCogTier as BoostCogTier,
)
from idleonwikibot.models.world_3.construction.construction_building import (
    ConstructionBuilding as ConstructionBuilding,
)
from idleonwikibot.models.world_3.construction.construction_cog_boost_area import (
    ConstructionCogBoostArea as ConstructionCogBoostArea,
)
from idleonwikibot.models.world_3.construction.construction_flag_requirement import (
    ConstructionFlagRequirement as ConstructionFlagRequirement,
)
from idleonwikibot.models.world_3.construction.jewel_cog_tier import (
    JewelCogTier as JewelCogTier,
)
from idleonwikibot.models.world_3.construction.refinery_cost import (
    RefineryCost as RefineryCost,
)
from idleonwikibot.models.world_3.construction.refinery_rules import (
    RefineryRules as RefineryRules,
)
from idleonwikibot.models.world_3.construction.refinery_salt_rank import (
    RefinerySaltRank as RefinerySaltRank,
)
from idleonwikibot.models.world_3.construction.refinery_unlock import (
    RefineryUnlock as RefineryUnlock,
)
from idleonwikibot.models.world_3.construction.salt_lick.salt_lick import (
    SaltLick as SaltLick,
)
from idleonwikibot.models.world_3.construction.shrines.construction_shrine import (
    ConstructionShrine as ConstructionShrine,
)
from idleonwikibot.models.world_3.construction.tiny_cog_bonus import (
    TinyCogBonus as TinyCogBonus,
)
from idleonwikibot.models.world_3.construction.tiny_cog_roll import (
    TinyCogRoll as TinyCogRoll,
)
from idleonwikibot.repos.world_3.construction.basic_cog_repo import (
    BasicCogBodyFacts as BasicCogBodyFacts,
)
from idleonwikibot.repos.world_3.construction.basic_cog_repo import (
    BasicCogTierRepo as BasicCogTierRepo,
)
from idleonwikibot.repos.world_3.construction.boost_cog_tier_repo import (
    BoostCogTierRepo as BoostCogTierRepo,
)
from idleonwikibot.repos.world_3.construction.cog_tier import CogTier as CogTier
from idleonwikibot.repos.world_3.construction.construction_building_repo import (
    ConstructionBuildingRepo as ConstructionBuildingRepo,
)
from idleonwikibot.repos.world_3.construction.construction_cog_boost_area_repo import (
    ConstructionCogBoostAreaRepo as ConstructionCogBoostAreaRepo,
)
from idleonwikibot.repos.world_3.construction.construction_flag_requirement_repo import (
    ConstructionFlagRequirementRepo as ConstructionFlagRequirementRepo,
)
from idleonwikibot.repos.world_3.construction.construction_flag_slot import (
    ConstructionFlagSlot as ConstructionFlagSlot,
)
from idleonwikibot.repos.world_3.construction.construction_flag_slot_repo import (
    ConstructionFlagSlotRepo as ConstructionFlagSlotRepo,
)
from idleonwikibot.repos.world_3.construction.construction_rules import (
    ConstructionRules as ConstructionRules,
)
from idleonwikibot.repos.world_3.construction.construction_rules_repo import (
    ConstructionRulesRepo as ConstructionRulesRepo,
)
from idleonwikibot.repos.world_3.construction.jewel_cog_tier_facts import (
    JewelCogTierFacts as JewelCogTierFacts,
)
from idleonwikibot.repos.world_3.construction.refinery_cost_repo import (
    RefineryCostRepo as RefineryCostRepo,
)
from idleonwikibot.repos.world_3.construction.refinery_rules_repo import (
    RefineryRulesRepo as RefineryRulesRepo,
)
from idleonwikibot.repos.world_3.construction.refinery_salt_rank_repo import (
    RefinerySaltRankRepo as RefinerySaltRankRepo,
)
from idleonwikibot.repos.world_3.construction.refinery_unlock_facts import (
    RefineryUnlockFacts as RefineryUnlockFacts,
)
from idleonwikibot.repos.world_3.construction.salt_lick.salt_lick_repo import (
    SaltLickRepo as SaltLickRepo,
)
from idleonwikibot.repos.world_3.construction.shrines.construction_shrine_repo import (
    ConstructionShrineRepo as ConstructionShrineRepo,
)
from idleonwikibot.repos.world_3.construction.tiny_cog_bonus_facts import (
    TinyCogBonusFacts as TinyCogBonusFacts,
)
from idleonwikibot.repos.world_3.construction.tiny_cog_roll_facts import (
    TinyCogRollFacts as TinyCogRollFacts,
)
