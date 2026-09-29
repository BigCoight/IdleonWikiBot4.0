import { BreedingUpgradeModel } from '../model/breedingUpgradeModel';
import { GameText } from '../model/gameText';

export class BreedingUpgradeBase { constructor(public index: number, public data: BreedingUpgradeModel) { } }



export const initBreedingUpgradeRepo = () => {
    return [    
        new BreedingUpgradeBase(0, <BreedingUpgradeModel>{
            "upgradeName": new GameText("No_Upgrade_Selected"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": undefined,
            "baseMatCost": 6,
            "costMatScale": 1.08,
            "baseCost": 0,
            "costScale": 1.15,
            "maxLevel": 100,
            "description": new GameText("TAP_AN_UPGRADE_ABOVE!_Also,_as_a_reward_for_reading_this,_I'll_let_you_know_that_upgrading_this_'nothing'_bonus_actually_boosts_breeding_exp_gain_1%_per_LV_lmao"),
            "boostEffect": new GameText("_"),
            "bonusQty": 0
        }),
        new BreedingUpgradeBase(1, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Gene_Splicing_}_Helps_unlock_next_Mob_type"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 0,
            "baseMatCost": 6,
            "costMatScale": 1.1,
            "baseCost": 3,
            "costScale": 2.5,
            "maxLevel": 20,
            "description": new GameText("Unlocks_Gene_Boosting,_which_increases_chance_to_breed_new_Mobs._Use_the_DNA_Splicer_tool_from_the_Town_Shop_to_get_Genes."),
            "boostEffect": new GameText("-}%_Gene_Boost_Cost"),
            "bonusQty": 4
        }),
        new BreedingUpgradeBase(2, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Egg_Capacity"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 3,
            "baseMatCost": 20,
            "costMatScale": 1.5,
            "baseCost": 10,
            "costScale": 100,
            "maxLevel": 5,
            "description": new GameText("Increases_the_maximum_number_of_eggs_your_incubator_can_hold._The_more_eggs_you_currently_hold,_the_rarer_it_is_to_get_a_new_one."),
            "boostEffect": new GameText("+}_Egg_Max"),
            "bonusQty": 1
        }),
        new BreedingUpgradeBase(3, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Breedability_Mobs"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 6,
            "baseMatCost": 5,
            "costMatScale": 1.25,
            "baseCost": 10,
            "costScale": 7,
            "maxLevel": 10,
            "description": new GameText("Unlocks_Breedability,_which_increases_chance_to_breed_new_Mobs._Put_a_'pink'_Mobs_in_the_Fenceyard_to_increase_their_multiplier."),
            "boostEffect": new GameText("+}%_Breedability_Spd"),
            "bonusQty": 25
        }),
        new BreedingUpgradeBase(4, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Fence_Extension"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 11,
            "baseMatCost": 30,
            "costMatScale": 1.16,
            "baseCost": 10,
            "costScale": 4,
            "maxLevel": 10,
            "description": new GameText("Increases_the_number_of_slots_in_your_Fence_Yard,_allowing_for_more_Mobs_to_roam_around,_free_range_style!"),
            "boostEffect": new GameText("+}_Fenceyard_Slots"),
            "bonusQty": 1
        }),
        new BreedingUpgradeBase(5, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Rarity_of_the_Egg"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 14,
            "baseMatCost": 35,
            "costMatScale": 1.25,
            "baseCost": 10,
            "costScale": 9,
            "maxLevel": 10,
            "description": new GameText("Unlocks_the_3rd_Multi,_Egg_Rarity._When_the_egg_incubator_is_full,_theres_a_chance_to_increase_the_rarity_of_another_egg!"),
            "boostEffect": new GameText("}x_Chance"),
            "bonusQty": 1
        }),
        new BreedingUpgradeBase(6, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Blooming_Axe"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 20,
            "baseMatCost": 40,
            "costMatScale": 1.1,
            "baseCost": 10,
            "costScale": 10,
            "maxLevel": 10,
            "description": new GameText("All_Mobs_do_more_damage_in_battle!"),
            "boostEffect": new GameText("+}%_Mob_Damage"),
            "bonusQty": 6
        }),
        new BreedingUpgradeBase(7, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Pastpresent_Brood"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 25,
            "baseMatCost": 45,
            "costMatScale": 1.6,
            "baseCost": 10,
            "costScale": 130,
            "maxLevel": 5,
            "description": new GameText("Unlocks_the_4th_Breeding_Multi,_Pastpres._This_increases_based_on_the_number_of_different_Mobs_discovered_from_the_previous_world."),
            "boostEffect": new GameText("}x_Bigger_Multi"),
            "bonusQty": 0.15
        }),
        new BreedingUpgradeBase(8, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Paint_Bucket"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 30,
            "baseMatCost": 50,
            "costMatScale": 1.05,
            "baseCost": 10,
            "costScale": 1.35,
            "maxLevel": 100,
            "description": new GameText("Unlocks_Shiny_Mob_Breeding._Shiny_Mobs_come_in_1_of_5_colours,_and_boost_their_Special_Passive_bonus_when_in_the_Fenceyard."),
            "boostEffect": new GameText("+}%_Base_Shiny_Chance"),
            "bonusQty": 2
        }),
        new BreedingUpgradeBase(9, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Overwhelmed_Golden_Egg"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 35,
            "baseMatCost": 55,
            "costMatScale": 1.6,
            "baseCost": 10,
            "costScale": 5,
            "maxLevel": 20,
            "description": new GameText("Your_New_Mob_Chance_is_multiplied_for_every_100_kitchen_upgrade_levels_across_all_kitchens!_So_200_Lvs_would_apply_it_twice!!"),
            "boostEffect": new GameText("}x_Multiplier_every_100_Upg"),
            "bonusQty": 0.02
        }),
        new BreedingUpgradeBase(10, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Failsafe_Restitution_Cloud"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 40,
            "baseMatCost": 60,
            "costMatScale": 1.08,
            "baseCost": 10,
            "costScale": 3.88,
            "maxLevel": 25,
            "description": new GameText("Unlocks_the_5th_Breeding_Multiplier,_Failure._This_increases_every_time_you_fail_to_get_a_new/shiny_Mob,_up_to_a_max,_and_depletes_when_you_succeed."),
            "boostEffect": new GameText("}_Maximum_Times"),
            "bonusQty": 10
        }),
        new BreedingUpgradeBase(11, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Shattershell_Iteration"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 45,
            "baseMatCost": 65,
            "costMatScale": 1.25,
            "baseCost": 10,
            "costScale": 34,
            "maxLevel": 10,
            "description": new GameText("Every_time_you_use_up_your_last_incubator_egg,_there_is_a_chance_to_produce_2_more_eggs_immediately."),
            "boostEffect": new GameText("}%_Chance"),
            "bonusQty": 8
        }),
        new BreedingUpgradeBase(12, <BreedingUpgradeModel>{
            "upgradeName": new GameText("Grand_Martial_of_Shinytown"),
            "filler": new GameText("Filler"),
            "material": new GameText("PetDeadCell"),
            "cost": 62,
            "baseMatCost": 3,
            "costMatScale": 1.01,
            "baseCost": 1000,
            "costScale": 2.85,
            "maxLevel": 300,
            "description": new GameText("Boosts_the_rate_at_which_Shiny_Mobs_level_up_from_being_in_the_fenceyard._This_will_help_you_rack_up_those_100+_Day_requirements!"),
            "boostEffect": new GameText("+}%_Shiny_Mob_LV_Up_Rate"),
            "bonusQty": 5
        })    
]
}
