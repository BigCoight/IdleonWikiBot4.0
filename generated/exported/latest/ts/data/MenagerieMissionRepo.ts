import { GameText } from '../model/gameText';
import { MenagerieMissionModel } from '../model/menagerieMissionModel';

export class MenagerieMissionBase { constructor(public index: number, public data: MenagerieMissionModel) { } }



export const initMenagerieMissionRepo = () => {
    return [    
        new MenagerieMissionBase(0, <MenagerieMissionModel>{
            "position": 0,
            "text": new GameText("Reach_a_Total_Account_LV_of_{"),
            "base": 4000,
            "step": 2000,
            "unit": new GameText("Account_LV")
        }),
        new MenagerieMissionBase(1, <MenagerieMissionModel>{
            "position": 1,
            "text": new GameText("Reach_Sneaking_Mastery_{"),
            "base": 1,
            "step": 1,
            "unit": new GameText("Sneaking_Mastery")
        }),
        new MenagerieMissionBase(2, <MenagerieMissionModel>{
            "position": 2,
            "text": new GameText("Achieve_{_Total_Spelunking_Depths"),
            "base": 500,
            "step": 500,
            "unit": new GameText("Total_Depths,_including_Manic")
        }),
        new MenagerieMissionBase(3, <MenagerieMissionModel>{
            "position": 3,
            "text": new GameText("Discover_{_different_Farming_Crop_types"),
            "base": 200,
            "step": 25,
            "unit": new GameText("Crops_Discovered")
        }),
        new MenagerieMissionBase(4, <MenagerieMissionModel>{
            "position": 4,
            "text": new GameText("Achieve_{_Endless_Summoning_victories"),
            "base": 50,
            "step": 50,
            "unit": new GameText("Victories")
        }),
        new MenagerieMissionBase(5, <MenagerieMissionModel>{
            "position": 5,
            "text": new GameText("Reach_{_total_Best_Waves_in_Worship"),
            "base": 500,
            "step": 200,
            "unit": new GameText("Best_Waves")
        }),
        new MenagerieMissionBase(6, <MenagerieMissionModel>{
            "position": 6,
            "text": new GameText("Reach_a_God_Rank_of_{_in_Divinity"),
            "base": 5,
            "step": 5,
            "unit": new GameText("God_Ranks")
        }),
        new MenagerieMissionBase(7, <MenagerieMissionModel>{
            "position": 7,
            "text": new GameText("Level_up_your_Turkey_Meal_to_Lv.{"),
            "base": 100,
            "step": 10,
            "unit": new GameText("Turkey_Meal_LVs")
        }),
        new MenagerieMissionBase(8, <MenagerieMissionModel>{
            "position": 8,
            "text": new GameText("Reach_Worker_Class_Lv.{_in_The_Clamworks"),
            "base": 3,
            "step": 1,
            "unit": new GameText("Worker_Class")
        }),
        new MenagerieMissionBase(9, <MenagerieMissionModel>{
            "position": 9,
            "text": new GameText("Defeat_{_Mr._Minehead_Depth_Charge_opponents"),
            "base": 9,
            "step": 3,
            "unit": new GameText("Minehead_wins")
        }),
        new MenagerieMissionBase(10, <MenagerieMissionModel>{
            "position": 10,
            "text": new GameText("Cook_up_{_different_Sushi_Types"),
            "base": 40,
            "step": 5,
            "unit": new GameText("Sushi_Types_Cooked")
        }),
        new MenagerieMissionBase(11, <MenagerieMissionModel>{
            "position": 11,
            "text": new GameText("Remove_{_obstructions_in_Jelly_Operator"),
            "base": 14,
            "step": 4,
            "unit": new GameText("Successful_Operations")
        }),
        new MenagerieMissionBase(12, <MenagerieMissionModel>{
            "position": 12,
            "text": new GameText("Earn_{_total_Opals_from_The_Hole"),
            "base": 400,
            "step": 50,
            "unit": new GameText("Opals_Earned")
        }),
        new MenagerieMissionBase(13, <MenagerieMissionModel>{
            "position": 13,
            "text": new GameText("Make_{_Glimbo_Trades"),
            "base": 1000,
            "step": 200,
            "unit": new GameText("Glimbo_Trades")
        }),
        new MenagerieMissionBase(14, <MenagerieMissionModel>{
            "position": 14,
            "text": new GameText("Press_the_giant_green_Button_{_times_in_W7"),
            "base": 150,
            "step": 25,
            "unit": new GameText("Button_Presses")
        }),
        new MenagerieMissionBase(15, <MenagerieMissionModel>{
            "position": 15,
            "text": new GameText("Find_{_Farming_Stickers"),
            "base": 80,
            "step": 10,
            "unit": new GameText("Farming_Stickers")
        }),
        new MenagerieMissionBase(16, <MenagerieMissionModel>{
            "position": 16,
            "text": new GameText("Achieve_a_Tome_Score_of_{"),
            "base": 35000,
            "step": 5000,
            "unit": new GameText("Tome_Score")
        }),
        new MenagerieMissionBase(17, <MenagerieMissionModel>{
            "position": 17,
            "text": new GameText("Collect_{_of_the_Rat_King's_Crowns_in_Gaming"),
            "base": 60,
            "step": 5,
            "unit": new GameText("Rat_King_Crowns")
        }),
        new MenagerieMissionBase(18, <MenagerieMissionModel>{
            "position": 18,
            "text": new GameText("Find_{_total_Artifact_findings_in_Sailing"),
            "base": 210,
            "step": 15,
            "unit": new GameText("Artifact_Findings")
        }),
        new MenagerieMissionBase(19, <MenagerieMissionModel>{
            "position": 19,
            "text": new GameText("Find_{_unique_items_as_shown_in_The_Slab"),
            "base": 1700,
            "step": 50,
            "unit": new GameText("Slab_Items")
        }),
        new MenagerieMissionBase(20, <MenagerieMissionModel>{
            "position": 20,
            "text": new GameText("Take_a_Copper_3d_Printer_Sample_of_$"),
            "base": 10,
            "step": 2,
            "unit": new GameText("Copper_Sample_Digits")
        }),
        new MenagerieMissionBase(21, <MenagerieMissionModel>{
            "position": 21,
            "text": new GameText("Greenstack_{_different_items"),
            "base": 250,
            "step": 30,
            "unit": new GameText("Greenstacks")
        }),
        new MenagerieMissionBase(22, <MenagerieMissionModel>{
            "position": 22,
            "text": new GameText("Beat_Showdown_{_in_the_Emperors_Castle"),
            "base": 100,
            "step": 25,
            "unit": new GameText("Emperor_Showdown_beaten")
        }),
        new MenagerieMissionBase(23, <MenagerieMissionModel>{
            "position": 23,
            "text": new GameText("Work_through_{_layers_across_all_Resource_Caverns"),
            "base": 60,
            "step": 20,
            "unit": new GameText("Cavern_Layer_Removals")
        }),
        new MenagerieMissionBase(24, <MenagerieMissionModel>{
            "position": 24,
            "text": new GameText("Own_at_least_$_Gaming_Bits"),
            "base": 80,
            "step": 10,
            "unit": new GameText("Gaming_Bits_owned")
        }),
        new MenagerieMissionBase(25, <MenagerieMissionModel>{
            "position": 25,
            "text": new GameText("Collect_{_Orion's_Fractal_Megafeathers"),
            "base": 20,
            "step": 5,
            "unit": new GameText("Fractal_Megafeathers")
        }),
        new MenagerieMissionBase(26, <MenagerieMissionModel>{
            "position": 26,
            "text": new GameText("Collect_{_Poppy's_Eclectic_Megafish"),
            "base": 6,
            "step": 3,
            "unit": new GameText("Eclectic_Megafish")
        }),
        new MenagerieMissionBase(27, <MenagerieMissionModel>{
            "position": 27,
            "text": new GameText("Collect_{_of_Bubba's_Chromatic_Megaflesh"),
            "base": 1,
            "step": 2,
            "unit": new GameText("Chromatic_Megaflesh")
        }),
        new MenagerieMissionBase(28, <MenagerieMissionModel>{
            "position": 28,
            "text": new GameText("Achieve_a_total_Palette_LV_of_{"),
            "base": 1500,
            "step": 150,
            "unit": new GameText("Palette_LVs")
        }),
        new MenagerieMissionBase(29, <MenagerieMissionModel>{
            "position": 29,
            "text": new GameText("Defeat_{_Summoning_Bosses"),
            "base": 25,
            "step": 5,
            "unit": new GameText("Summoning_Boss_Kills")
        }),
        new MenagerieMissionBase(30, <MenagerieMissionModel>{
            "position": 30,
            "text": new GameText("Achieve_{_Deathnote_PTS_for_the_Bosses_Page"),
            "base": 25,
            "step": 15,
            "unit": new GameText("Deathnote_Boss_PTS")
        }),
        new MenagerieMissionBase(31, <MenagerieMissionModel>{
            "position": 31,
            "text": new GameText("Achieve_a_total_Sigil_LV_of_{"),
            "base": 80,
            "step": 10,
            "unit": new GameText("Sigil_LVs")
        }),
        new MenagerieMissionBase(32, <MenagerieMissionModel>{
            "position": 32,
            "text": new GameText("Achieve_{_total_Killroy_Prime_kills"),
            "base": 150000,
            "step": 50000,
            "unit": new GameText("total_Killroy_Prime_kills")
        }),
        new MenagerieMissionBase(33, <MenagerieMissionModel>{
            "position": 33,
            "text": new GameText("Claim_{_Celestial_Skulls_from_the_Rift"),
            "base": 10,
            "step": 15,
            "unit": new GameText("total_Celestial_Skulls")
        })    
]
}
