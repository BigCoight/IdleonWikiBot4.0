"""Every repository at The Caverns and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.rule_price import RulePrice as RulePrice
from idleonwikibot.models._core.rule_price import RuleStep as RuleStep
from idleonwikibot.models._core.rule_price import RuleTested as RuleTested
from idleonwikibot.models._core.rule_price import RuleValue as RuleValue
from idleonwikibot.models.world_5.the_caverns.bolaia_study import (
    BolaiaStudy as BolaiaStudy,
)
from idleonwikibot.models.world_5.the_caverns.building import HoleBuilding as HoleBuilding
from idleonwikibot.models.world_5.the_caverns.building import (
    SchematicSlot as SchematicSlot,
)
from idleonwikibot.models.world_5.the_caverns.camp_row import CampEntry as CampEntry
from idleonwikibot.models.world_5.the_caverns.cosmo_upgrade import (
    CosmoUpgrade as CosmoUpgrade,
)
from idleonwikibot.models.world_5.the_caverns.cove_upgrade import (
    CoveUpgrade as CoveUpgrade,
)
from idleonwikibot.models.world_5.the_caverns.fountain.fountain_bar import (
    FountainBar as FountainBar,
)
from idleonwikibot.models.world_5.the_caverns.fountain.fountain_upgrade import (
    FountainUpgrade as FountainUpgrade,
)
from idleonwikibot.models.world_5.the_caverns.fountain.fountain_upgrade_fill import (
    FountainUpgradeFill as FountainUpgradeFill,
)
from idleonwikibot.models.world_5.the_caverns.gambit_bonus import (
    GambitBonus as GambitBonus,
)
from idleonwikibot.models.world_5.the_caverns.hole_measurement import (
    HoleMeasurement as HoleMeasurement,
)
from idleonwikibot.models.world_5.the_caverns.hole_measurement import (
    MeasurementStat as MeasurementStat,
)
from idleonwikibot.models.world_5.the_caverns.hole_rules import HoleRules as HoleRules
from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_collectible_page import (
    JarCollectiblePage as JarCollectiblePage,
)
from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_rupie import (
    JarRupie as JarRupie,
)
from idleonwikibot.models.world_5.the_caverns.jar_collectibles.jar_type import (
    JarType as JarType,
)
from idleonwikibot.models.world_5.the_caverns.layered_cavern import (
    LayeredCavern as LayeredCavern,
)
from idleonwikibot.models.world_5.the_caverns.monuments.bravery_enemy import (
    BraveryEnemy as BraveryEnemy,
)
from idleonwikibot.models.world_5.the_caverns.monuments.bravery_enemy import (
    BraveryScript as BraveryScript,
)
from idleonwikibot.models.world_5.the_caverns.monuments.bravery_overflow_name import (
    BraveryOverflowName as BraveryOverflowName,
)
from idleonwikibot.models.world_5.the_caverns.monuments.bravery_sword import (
    BraverySword as BraverySword,
)
from idleonwikibot.models.world_5.the_caverns.monuments.justice_case import (
    JusticeCase as JusticeCase,
)
from idleonwikibot.models.world_5.the_caverns.monuments.justice_case import (
    JusticeSpeaker as JusticeSpeaker,
)
from idleonwikibot.models.world_5.the_caverns.monuments.justice_ending import (
    JusticeEnding as JusticeEnding,
)
from idleonwikibot.models.world_5.the_caverns.monuments.justice_rule import (
    JusticeLooseChange as JusticeLooseChange,
)
from idleonwikibot.models.world_5.the_caverns.monuments.justice_rule import (
    JusticeRule as JusticeRule,
)
from idleonwikibot.models.world_5.the_caverns.monuments.justice_rule import (
    JusticeVerdict as JusticeVerdict,
)
from idleonwikibot.models.world_5.the_caverns.monuments.made_monument import (
    MadeMonument as MadeMonument,
)
from idleonwikibot.models.world_5.the_caverns.monuments.monument import (
    Monument as Monument,
)
from idleonwikibot.models.world_5.the_caverns.monuments.monument_chest import (
    MonumentChest as MonumentChest,
)
from idleonwikibot.models.world_5.the_caverns.monuments.monument_reward import (
    MonumentReward as MonumentReward,
)
from idleonwikibot.models.world_5.the_caverns.monuments.monument_reward_wave import (
    MonumentRewardWave as MonumentRewardWave,
)
from idleonwikibot.models.world_5.the_caverns.monuments.monument_unlock import (
    MonumentUnlock as MonumentUnlock,
)
from idleonwikibot.models.world_5.the_caverns.occurrence import Occurrence as Occurrence
from idleonwikibot.models.world_5.the_caverns.the_bell.bell import (
    BellAction as BellAction,
)
from idleonwikibot.models.world_5.the_caverns.the_bell.bell import BellBonus as BellBonus
from idleonwikibot.models.world_5.the_caverns.the_bell.bell_method import (
    BellMethod as BellMethod,
)
from idleonwikibot.models.world_5.the_caverns.the_den.amp_debuff import (
    AmpDebuff as AmpDebuff,
)
from idleonwikibot.models.world_5.the_caverns.the_den.den_amplifier import (
    DenAmplifier as DenAmplifier,
)
from idleonwikibot.models.world_5.the_caverns.the_harp.harp import HarpNote as HarpNote
from idleonwikibot.models.world_5.the_caverns.the_harp.harp_string import (
    HarpString as HarpString,
)
from idleonwikibot.models.world_5.the_caverns.the_lamp.lamp_wish import (
    LampWish as LampWish,
)
from idleonwikibot.models.world_5.the_caverns.the_lamp.lamp_wish_cost import (
    LampWishCost as LampWishCost,
)
from idleonwikibot.models.world_5.the_caverns.well_sediment import (
    WellSediment as WellSediment,
)
from idleonwikibot.repos.world_5.the_caverns.bolaia_studies.bolaia_study_repo import (
    BolaiaStudyRepo as BolaiaStudyRepo,
)
from idleonwikibot.repos.world_5.the_caverns.bolaia_studies.study import Study as Study
from idleonwikibot.repos.world_5.the_caverns.bolaia_studies.study import (
    StudyBonusRepo as StudyBonusRepo,
)
from idleonwikibot.repos.world_5.the_caverns.cavern_step_rules_repo import (
    BellPingCostRepo as BellPingCostRepo,
)
from idleonwikibot.repos.world_5.the_caverns.cavern_step_rules_repo import (
    BraveryWaveHpRepo as BraveryWaveHpRepo,
)
from idleonwikibot.repos.world_5.the_caverns.cavern_step_rules_repo import (
    GloomieKillsRepo as GloomieKillsRepo,
)
from idleonwikibot.repos.world_5.the_caverns.cavern_step_rules_repo import (
    HoundOpalScoreRepo as HoundOpalScoreRepo,
)
from idleonwikibot.repos.world_5.the_caverns.cavern_step_rules_repo import (
    MonarchHpRepo as MonarchHpRepo,
)
from idleonwikibot.repos.world_5.the_caverns.cosmo_upgrade_repo import (
    CosmoUpgradeRepo as CosmoUpgradeRepo,
)
from idleonwikibot.repos.world_5.the_caverns.cove_upgrade_repo import Cove as Cove
from idleonwikibot.repos.world_5.the_caverns.cove_upgrade_repo import (
    CoveUpgradeRepo as CoveUpgradeRepo,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_bar_repo import (
    FountainBarFills as FountainBarFills,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_bar_repo import (
    FountainBarNeedsRepo as FountainBarNeedsRepo,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_bar_repo import (
    FountainBarRepo as FountainBarRepo,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_bar_repo import (
    FountainBarSpeedRepo as FountainBarSpeedRepo,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_fill_repo import (
    FountainUpgradeFillRepo as FountainUpgradeFillRepo,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_repo import (
    Fountain as Fountain,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_repo import (
    FountainUpgradeRepo as FountainUpgradeRepo,
)
from idleonwikibot.repos.world_5.the_caverns.gambit.gambit import Gambit as Gambit
from idleonwikibot.repos.world_5.the_caverns.gambit.gambit import (
    GambitNeedRepo as GambitNeedRepo,
)
from idleonwikibot.repos.world_5.the_caverns.gambit.gambit import (
    GambitPointsRepo as GambitPointsRepo,
)
from idleonwikibot.repos.world_5.the_caverns.gambit.gambit_bonus_repo import (
    GambitBonusRepo as GambitBonusRepo,
)
from idleonwikibot.repos.world_5.the_caverns.hole_building_repo import (
    HoleBuildingRepo as HoleBuildingRepo,
)
from idleonwikibot.repos.world_5.the_caverns.hole_rules_repo import (
    HoleRulesRepo as HoleRulesRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible import (
    JarCollectible as JarCollectible,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible_page_repo import (
    JarCollectiblePageRepo as JarCollectiblePageRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible_repo import (
    JarCollectibleRepo as JarCollectibleRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_cost_repo import (
    JarCostRepo as JarCostRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_rupie_repo import (
    JarRupieRepo as JarRupieRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_type_repo import (
    JarTypeRepo as JarTypeRepo,
)
from idleonwikibot.repos.world_5.the_caverns.layered_cavern_repo import (
    LayeredCavernRepo as LayeredCavernRepo,
)
from idleonwikibot.repos.world_5.the_caverns.layered_cavern_repo import (
    LayerEfficiencyRepo as LayerEfficiencyRepo,
)
from idleonwikibot.repos.world_5.the_caverns.layered_cavern_repo import (
    LayerResourceRepo as LayerResourceRepo,
)
from idleonwikibot.repos.world_5.the_caverns.majiks import Majik as Majik
from idleonwikibot.repos.world_5.the_caverns.measurements.hole_measurement_repo import (
    HoleMeasurementRepo as HoleMeasurementRepo,
)
from idleonwikibot.repos.world_5.the_caverns.measurements.hole_measurement_repo import (
    MeasurementStatRepo as MeasurementStatRepo,
)
from idleonwikibot.repos.world_5.the_caverns.measurements.measurement_rules_facts import (
    MeasurementRulesFacts as MeasurementRulesFacts,
)
from idleonwikibot.repos.world_5.the_caverns.measurements.measurements import (
    Measurement as Measurement,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_overflow_name_facts import (
    BraveryOverflowNameFacts as BraveryOverflowNameFacts,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_script import (
    BraveryEnemyRepo as BraveryEnemyRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_script import (
    BraveryScriptRepo as BraveryScriptRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_sword_repo import (
    BraverySwordRepo as BraverySwordRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_cases import (
    JusticeCaseRepo as JusticeCaseRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_cases import (
    JusticeCases as JusticeCases,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_cases import (
    JusticeLooseChangeRepo as JusticeLooseChangeRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_cases import (
    JusticeSpeakerRepo as JusticeSpeakerRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_cases import (
    JusticeVerdictRepo as JusticeVerdictRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_ending_facts import (
    JusticeEndingFacts as JusticeEndingFacts,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_rule_facts import (
    JusticeRuleFacts as JusticeRuleFacts,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.made_monument_repo import (
    MadeMonumentRepo as MadeMonumentRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_chest_repo import (
    MonumentChestRepo as MonumentChestRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_repo import (
    MonumentRepo as MonumentRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_reward_repo import (
    MonumentRewardRepo as MonumentRewardRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_reward_wave_facts import (
    MonumentRewardWaveFacts as MonumentRewardWaveFacts,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_rules import (
    MonumentRules as MonumentRules,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_unlock_repo import (
    MonumentUnlockRepo as MonumentUnlockRepo,
)
from idleonwikibot.repos.world_5.the_caverns.occurrence_repo import (
    OccurrenceRepo as OccurrenceRepo,
)
from idleonwikibot.repos.world_5.the_caverns.schematics import (
    SchematicRepo as SchematicRepo,
)
from idleonwikibot.repos.world_5.the_caverns.schematics import (
    SchematicSlotRepo as SchematicSlotRepo,
)
from idleonwikibot.repos.world_5.the_caverns.schematics import (
    SchematicsOfferedRepo as SchematicsOfferedRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_action_repo import (
    BellActionRepo as BellActionRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_bonus_repo import (
    BellBonusRepo as BellBonusRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_method_odds_record_facts import (
    BellMethodOddsRecordFacts as BellMethodOddsRecordFacts,
)
from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_method_repo import (
    BellMethodRepo as BellMethodRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_den.amp_debuff_facts import (
    AmpDebuffFacts as AmpDebuffFacts,
)
from idleonwikibot.repos.world_5.the_caverns.the_den.amplifiers import (
    Amplifier as Amplifier,
)
from idleonwikibot.repos.world_5.the_caverns.the_den.amplifiers import (
    AmpMultiRepo as AmpMultiRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_den.den_amplifier_repo import (
    DenAmplifierRepo as DenAmplifierRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_harp.harp_note_cost_repo import (
    HarpNoteCostRepo as HarpNoteCostRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_harp.harp_note_repo import (
    HarpNoteRepo as HarpNoteRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_harp.harp_rules_record_facts import (
    HarpRulesRecordFacts as HarpRulesRecordFacts,
)
from idleonwikibot.repos.world_5.the_caverns.the_harp.harp_string_repo import (
    HarpStringRepo as HarpStringRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_lamp.lamp_wish_costs import (
    LampWishCostFacts as LampWishCostFacts,
)
from idleonwikibot.repos.world_5.the_caverns.the_lamp.lamp_wish_costs import (
    LampWishCostStepRepo as LampWishCostStepRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_lamp.lamp_wishes import Lamp as Lamp
from idleonwikibot.repos.world_5.the_caverns.the_lamp.lamp_wishes import (
    LampWishRepo as LampWishRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_well.well_opal_cost_repo import (
    WellOpalCostRepo as WellOpalCostRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_well.well_sediment_repo import (
    WellSedimentRepo as WellSedimentRepo,
)
from idleonwikibot.repos.world_5.the_caverns.villager_exp_repo import (
    VillagerExpRepo as VillagerExpRepo,
)
from idleonwikibot.repos.world_5.the_caverns.villager_repo import (
    VillagerRepo as VillagerRepo,
)
