import { GameText } from '../model/gameText';
import { SkillModel } from '../model/skillModel';

export class SkillBase { constructor(public index: number, public data: SkillModel) { } }



export const initSkillRepo = () => {
    return [    
        new SkillBase(0, <SkillModel>{
            "index": 0,
            "name": new GameText("Mining"),
            "statistics": [
                new GameText("Mining_Efficiency:"),
                new GameText("Mining_Speed:"),
                new GameText("Multi-Ore_Drop_Chance:"),
                new GameText("Ore_Value_Per_Drop:"),
                new GameText("EXP_Multiplier:"),
                new GameText("Minigame_Reward_Multi:"),
                new GameText("Chance_To_Mine_Rock:"),
                new GameText("Max_Ores_per_Slot:")
            ]
        }),
        new SkillBase(1, <SkillModel>{
            "index": 1,
            "name": new GameText("Smithing"),
            "statistics": [
                new GameText("Special_Craft_Chance:"),
                new GameText("Production_Speed:"),
                new GameText("Speed_Multi_from_AGI:"),
                new GameText("EXP_Multiplier:")
            ]
        }),
        new SkillBase(2, <SkillModel>{
            "index": 2,
            "name": new GameText("Chopping"),
            "statistics": [
                new GameText("Choppin_Efficiency:"),
                new GameText("Choppin_Speed:"),
                new GameText("Multi-Log_Drop_Chance:"),
                new GameText("Log_Value_Per_Drop:"),
                new GameText("EXP_Multiplier:"),
                new GameText("Minigame_Reward_Multi:"),
                new GameText("Chance_To_Chop_Tree:"),
                new GameText("Max_Logs_per_Slot:")
            ]
        }),
        new SkillBase(3, <SkillModel>{
            "index": 3,
            "name": new GameText("Fishing"),
            "statistics": [
                new GameText("Fishing_Efficiency:"),
                new GameText("Average_Catch_Time:"),
                new GameText("Multi-Fish_Chance:"),
                new GameText("Fish_Value_Per_Drop:"),
                new GameText("EXP_Multiplier:"),
                new GameText("Minigame_Reward_Multi:"),
                new GameText("Max_Fish_per_Slot:")
            ]
        }),
        new SkillBase(4, <SkillModel>{
            "index": 4,
            "name": new GameText("Alchemy"),
            "statistics": [
                new GameText("Your_Cauldron:"),
                new GameText("Total_Brew_Speed:"),
                new GameText("Speed_Multi_from_WIS:"),
                new GameText("EXP_Multiplier:")
            ]
        }),
        new SkillBase(5, <SkillModel>{
            "index": 5,
            "name": new GameText("Catching"),
            "statistics": [
                new GameText("Catching_Efficiency:"),
                new GameText("Catching_Speed:"),
                new GameText("Multi-Bug_Chance:"),
                new GameText("Bug_Value_Per_Drop:"),
                new GameText("EXP_Multiplier:"),
                new GameText("Minigame_Reward_Multi:"),
                new GameText("Max_Bugs_per_Slot:")
            ]
        }),
        new SkillBase(6, <SkillModel>{
            "index": 6,
            "name": new GameText("Trapping"),
            "statistics": [
                new GameText("Trapping_Efficiency:"),
                new GameText("Bonus_Capture_for_Critters"),
                new GameText("_on_Current_Map:"),
                new GameText("EXP_Multiplier:"),
                new GameText("Minigame_Reward_Multi:"),
                new GameText("Current_Active_Traps:")
            ]
        }),
        new SkillBase(7, <SkillModel>{
            "index": 7,
            "name": new GameText("Construction"),
            "statistics": [
                new GameText("Build_Rate:"),
                new GameText("Speed_Multi_from_STR:"),
                new GameText("EXP_Multiplier:"),
                new GameText("Trimmed_Slot_Speed:"),
                new GameText("Printer_Sample_Rate:")
            ]
        }),
        new SkillBase(8, <SkillModel>{
            "index": 8,
            "name": new GameText("Worship"),
            "statistics": [
                new GameText("Worship_Efficiency:"),
                new GameText("Bonus_Souls_on_This_Map:"),
                new GameText("Charge_Speed:"),
                new GameText("EXP_Multiplier:"),
                new GameText("Minigame_Reward_Multi:"),
                new GameText("Current_Charge:")
            ]
        }),
        new SkillBase(9, <SkillModel>{
            "index": 9,
            "name": new GameText("Cooking"),
            "statistics": [
                new GameText("Cooking_Efficiency:"),
                new GameText("EXP_Multiplier:"),
                new GameText("Bonus_Ladles_from_Efficiency:")
            ]
        }),
        new SkillBase(10, <SkillModel>{
            "index": 10,
            "name": new GameText("Breeding"),
            "statistics": [
                new GameText("EXP_Multiplier:"),
                new GameText("杆Breeding_Lv_and_EXP_are_shared"),
                new GameText("between_all_characters")
            ]
        }),
        new SkillBase(11, <SkillModel>{
            "index": 11,
            "name": new GameText("Laboratory"),
            "statistics": [
                new GameText("Lab_Efficiency:"),
                new GameText("EXP_Multiplier:"),
                new GameText("Total_Line_Width:"),
                new GameText("EXP_from_Lab_Efficiency:")
            ]
        }),
        new SkillBase(12, <SkillModel>{
            "index": 12,
            "name": new GameText("Sailing"),
            "statistics": [
                new GameText("Boat_Speed_Multi:"),
                new GameText("EXP_Multi:"),
                new GameText("Sailing_Time_to_claim:"),
                new GameText("Artifact_Find_Chance:"),
                new GameText("Loot_Value_Multi:"),
                new GameText("Captain_EXP_Multi:"),
                new GameText("杆Sailing_Lv_and_EXP_are_shared"),
                new GameText("between_all_characters")
            ]
        }),
        new SkillBase(13, <SkillModel>{
            "index": 13,
            "name": new GameText("Divinity"),
            "statistics": [
                new GameText("Div_Pts_per_hr:"),
                new GameText("EXP_Multi:"),
                new GameText("Current_Link:"),
                new GameText("Current_Style:")
            ]
        }),
        new SkillBase(14, <SkillModel>{
            "index": 14,
            "name": new GameText("Gaming"),
            "statistics": [
                new GameText("Sprouts_to_harvest:"),
                new GameText("Total_Bit_Multi:"),
                new GameText("EXP_Multi:"),
                new GameText("杆Gaming_Lv_and_EXP_are_shared"),
                new GameText("between_all_characters")
            ]
        }),
        new SkillBase(15, <SkillModel>{
            "index": 15,
            "name": new GameText("Farming"),
            "statistics": [
                new GameText("Crop_Value_Multi:"),
                new GameText("Farming_Speed_Multi:"),
                new GameText("Crop_Evolution_Multi:"),
                new GameText("EXP_Multi:"),
                new GameText("Magic_Bean_Bonus:"),
                new GameText("Land_Rank_EXP_Multi:"),
                new GameText("杆Farming_Lv_and_EXP_are_shared"),
                new GameText("between_all_characters")
            ]
        }),
        new SkillBase(16, <SkillModel>{
            "index": 16,
            "name": new GameText("Sneaking"),
            "statistics": [
                new GameText("Ninja_Twin_Stealth:"),
                new GameText("EXP_Multi:")
            ]
        }),
        new SkillBase(17, <SkillModel>{
            "index": 17,
            "name": new GameText("Summoning"),
            "statistics": [
                new GameText("(W)_Essence_Gain:"),
                new GameText("(G)_Essence_Gain:"),
                new GameText("(Y)_Essence_Gain:"),
                new GameText("(B)_Essence_Gain:"),
                new GameText("(P)_Essence_Gain:"),
                new GameText("(R)_Essence_Gain:"),
                new GameText("(C)_Essence_Gain:"),
                new GameText("(T)_Essence_Gain:"),
                new GameText("EXP_Multi:"),
                new GameText("杆Summoning_Lv_and_EXP_are_shared"),
                new GameText("between_all_characters")
            ]
        }),
        new SkillBase(18, <SkillModel>{
            "index": 18,
            "name": new GameText("Spelunking"),
            "statistics": [
                new GameText("Spelunking_Efficiency:"),
                new GameText("Spelunking_Speed:"),
                new GameText("Multi-Page_Drop_Chance:"),
                new GameText("Page_Value_Per_Drop:"),
                new GameText("EXP_Multi:"),
                new GameText("(Cave_Delving_Info)"),
                new GameText("Total_POW_Multi:"),
                new GameText("Total_Amber_gain_Multi:")
            ]
        }),
        new SkillBase(19, <SkillModel>{
            "index": 19,
            "name": new GameText("Research"),
            "statistics": [
                new GameText("Current_EXP_gain:"),
                new GameText("EXP_Multi:"),
                new GameText("AFK_Gains_rate:"),
                new GameText("杆Research_Lv_and_EXP_are_shared"),
                new GameText("between_all_characters")
            ]
        }),
        new SkillBase(20, <SkillModel>{
            "index": 20,
            "name": new GameText("21"),
            "statistics": [
                new GameText("5")
            ]
        }),
        new SkillBase(21, <SkillModel>{
            "index": 21,
            "name": new GameText("22"),
            "statistics": [
                new GameText("5")
            ]
        }),
        new SkillBase(22, <SkillModel>{
            "index": 22,
            "name": new GameText("23"),
            "statistics": [
                new GameText("5")
            ]
        }),
        new SkillBase(23, <SkillModel>{
            "index": 23,
            "name": new GameText("24"),
            "statistics": [
                new GameText("5")
            ]
        })    
]
}
