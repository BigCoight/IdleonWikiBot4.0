import { BallotBonusModel } from '../model/ballotBonusModel';
import { GameText } from '../model/gameText';

export class BallotBonusBase { constructor(public index: number, public data: BallotBonusModel) { } }



export const initBallotBonusRepo = () => {
    return [    
        new BallotBonusBase(0, <BallotBonusModel>{
            "index": 0,
            "description": new GameText("All_your_characters_deal_}x_more_damage_to_enemies"),
            "bonus": 25,
            "requirement": 0
        }),
        new BallotBonusBase(1, <BallotBonusModel>{
            "index": 1,
            "description": new GameText("All_your_characters_deal_}x_more_damage_to_enemies"),
            "bonus": 25,
            "requirement": 0
        }),
        new BallotBonusBase(2, <BallotBonusModel>{
            "index": 2,
            "description": new GameText("Increases_STR_AGI_WIS_and_LUK_for_all_characters_by_+{%"),
            "bonus": 15,
            "requirement": 0
        }),
        new BallotBonusBase(3, <BallotBonusModel>{
            "index": 3,
            "description": new GameText("Increases_Defence_and_Accuracy_by_+{%_for_all_characters"),
            "bonus": 30,
            "requirement": 0
        }),
        new BallotBonusBase(4, <BallotBonusModel>{
            "index": 4,
            "description": new GameText("Logging_in_each_day_gives_+{_more_GP_to_your_guild_than_you_normally_do"),
            "bonus": 30,
            "requirement": 0
        }),
        new BallotBonusBase(5, <BallotBonusModel>{
            "index": 5,
            "description": new GameText("}x_Kill_per_Kill,_making_monster_kills_worth_more_for_portals_and_Deathnote"),
            "bonus": 20,
            "requirement": 0
        }),
        new BallotBonusBase(6, <BallotBonusModel>{
            "index": 6,
            "description": new GameText("+{%_AFK_gain_for_both_fighting_and_skills_for_all_characters"),
            "bonus": 15,
            "requirement": 0
        }),
        new BallotBonusBase(7, <BallotBonusModel>{
            "index": 7,
            "description": new GameText("Boosts_all_Mining_EXP_gain_and_Mining_Efficiency_by_+{%"),
            "bonus": 42,
            "requirement": 0
        }),
        new BallotBonusBase(8, <BallotBonusModel>{
            "index": 8,
            "description": new GameText("Boosts_all_Fishing_EXP_gain_and_Fishing_Efficiency_by_+{%"),
            "bonus": 50,
            "requirement": 0
        }),
        new BallotBonusBase(9, <BallotBonusModel>{
            "index": 9,
            "description": new GameText("Boosts_all_Choppin'_EXP_gain_and_Choppin'_Efficiency_by_+{%"),
            "bonus": 38,
            "requirement": 0
        }),
        new BallotBonusBase(10, <BallotBonusModel>{
            "index": 10,
            "description": new GameText("Boosts_all_Catching_EXP_gain_and_Catching_Efficiency_by_+{%"),
            "bonus": 46,
            "requirement": 0
        }),
        new BallotBonusBase(11, <BallotBonusModel>{
            "index": 11,
            "description": new GameText("Increases_the_amount_of_resources_produced_by_the_3D_Printer_by_}x"),
            "bonus": 20,
            "requirement": 3
        }),
        new BallotBonusBase(12, <BallotBonusModel>{
            "index": 12,
            "description": new GameText("Boosts_liquid_generation_rate_for_all_Alchemy_liquids_by_+{%"),
            "bonus": 25,
            "requirement": 0
        }),
        new BallotBonusBase(13, <BallotBonusModel>{
            "index": 13,
            "description": new GameText("Boosts_all_Cooking_EXP_gain_and_Cooking_Speed_by_+{%"),
            "bonus": 63,
            "requirement": 4
        }),
        new BallotBonusBase(14, <BallotBonusModel>{
            "index": 14,
            "description": new GameText("Boosts_Dungeon_Credit_and_Dungeon_Flurbo_gain_by_}x"),
            "bonus": 50,
            "requirement": 0
        }),
        new BallotBonusBase(15, <BallotBonusModel>{
            "index": 15,
            "description": new GameText("All_your_characters_gain_+{%_more_Class_EXP_from_monsters"),
            "bonus": 60,
            "requirement": 0
        }),
        new BallotBonusBase(16, <BallotBonusModel>{
            "index": 16,
            "description": new GameText("Speeds_up_Egg_Incubation_time_and_Breeding_EXP_gain_by_+{%"),
            "bonus": 50,
            "requirement": 4
        }),
        new BallotBonusBase(17, <BallotBonusModel>{
            "index": 17,
            "description": new GameText("Boosts_Sigil_EXP_gain_by_}x,_still_requires_Sigils_active_in_Lab"),
            "bonus": 80,
            "requirement": 4
        }),
        new BallotBonusBase(18, <BallotBonusModel>{
            "index": 18,
            "description": new GameText("Boosts_Construction_Build_Rate_and_Construction_EXP_gain_by_+{%"),
            "bonus": 40,
            "requirement": 3
        }),
        new BallotBonusBase(19, <BallotBonusModel>{
            "index": 19,
            "description": new GameText("Boosts_Shrine_EXP_gain_by_a_staggering_}x"),
            "bonus": 53,
            "requirement": 3
        }),
        new BallotBonusBase(20, <BallotBonusModel>{
            "index": 20,
            "description": new GameText("Boosts_Artifact_Find_chance_in_Sailing_by_}x"),
            "bonus": 31,
            "requirement": 5
        }),
        new BallotBonusBase(21, <BallotBonusModel>{
            "index": 21,
            "description": new GameText("Boosts_New_Species_chance_when_using_DNA_in_Gaming_by_}x"),
            "bonus": 80,
            "requirement": 5
        }),
        new BallotBonusBase(22, <BallotBonusModel>{
            "index": 22,
            "description": new GameText("Find_+{%_more_Gold_Nuggets_when_digging_with_the_Shovel_in_Gaming"),
            "bonus": 75,
            "requirement": 5
        }),
        new BallotBonusBase(23, <BallotBonusModel>{
            "index": 23,
            "description": new GameText("Boosts_Divinity_PTS_gain_by_}x_and_Divinity_EXP_Gain_by_+{%"),
            "bonus": 60,
            "requirement": 5
        }),
        new BallotBonusBase(24, <BallotBonusModel>{
            "index": 24,
            "description": new GameText("Boosts_Sailing_Captain_EXP_gain_and_Sailing_Speed_by_}x"),
            "bonus": 50,
            "requirement": 5
        }),
        new BallotBonusBase(25, <BallotBonusModel>{
            "index": 25,
            "description": new GameText("Boosts_Sneaking_Stealth_by_}x_and_EXP_Gain_by_+{%_for_all_your_Ninja_Twins"),
            "bonus": 65,
            "requirement": 6
        }),
        new BallotBonusBase(26, <BallotBonusModel>{
            "index": 26,
            "description": new GameText("Boosts_bonuses_from_all_Golden_Food_by_+{%"),
            "bonus": 30,
            "requirement": 0
        }),
        new BallotBonusBase(27, <BallotBonusModel>{
            "index": 27,
            "description": new GameText("Increases_Drop_Rate_for_all_your_characters_by_+{%"),
            "bonus": 38,
            "requirement": 0
        }),
        new BallotBonusBase(28, <BallotBonusModel>{
            "index": 28,
            "description": new GameText("Boosts_Summoning_EXP_gain_by_+{%_and_all_Essence_gained_by_}x"),
            "bonus": 40,
            "requirement": 6
        }),
        new BallotBonusBase(29, <BallotBonusModel>{
            "index": 29,
            "description": new GameText("Boosts_Crop_Value,_and_Farming_EXP_gain,_AND_Next_Crop_Chance_by_+{%"),
            "bonus": 40,
            "requirement": 6
        }),
        new BallotBonusBase(30, <BallotBonusModel>{
            "index": 30,
            "description": new GameText("Increases_Trapping_EXP_gain_and_Worship_EXP_gain_by_+{%"),
            "bonus": 54,
            "requirement": 3
        }),
        new BallotBonusBase(31, <BallotBonusModel>{
            "index": 31,
            "description": new GameText("Increases_Lab_EXP_gain_by_+{%"),
            "bonus": 90,
            "requirement": 4
        }),
        new BallotBonusBase(32, <BallotBonusModel>{
            "index": 32,
            "description": new GameText("Boosts_Equinox_Bar_Fill_rate_by_}x"),
            "bonus": 40,
            "requirement": 3
        }),
        new BallotBonusBase(33, <BallotBonusModel>{
            "index": 33,
            "description": new GameText("Boosts_Refinery_Cycle_Speed_by_+{%"),
            "bonus": 50,
            "requirement": 3
        }),
        new BallotBonusBase(34, <BallotBonusModel>{
            "index": 34,
            "description": new GameText("Increases_cash_earned_from_monsters_by_+{%"),
            "bonus": 52,
            "requirement": 0
        })    
]
}
