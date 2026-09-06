import { ExoticMarketUpgradeModel } from '../model/exoticMarketUpgradeModel';
import { GameText } from '../model/gameText';

export class ExoticMarketUpgradeBase { constructor(public index: number, public data: ExoticMarketUpgradeModel) { } }



export const initExoticMarketRepo = () => {
    return [    
        new ExoticMarketUpgradeBase(0, <ExoticMarketUpgradeModel>{
            "name": new GameText("SPROUTLUCK_I"),
            "bonus": new GameText("}x_crop_evolution_chance"),
            "x1": 3,
            "x2": 500,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(1, <ExoticMarketUpgradeModel>{
            "name": new GameText("SPROUTLUCK_II"),
            "bonus": new GameText("}x_crop_evolution_chance"),
            "x1": 5,
            "x2": 600,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(2, <ExoticMarketUpgradeModel>{
            "name": new GameText("SPROUTLUCK_III"),
            "bonus": new GameText("}x_crop_evolution_chance"),
            "x1": 6,
            "x2": 700,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(3, <ExoticMarketUpgradeModel>{
            "name": new GameText("SPROUTLUCK_IV"),
            "bonus": new GameText("}x_crop_evolution_chance"),
            "x1": 7,
            "x2": 800,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(4, <ExoticMarketUpgradeModel>{
            "name": new GameText("GENEOLOGY_I"),
            "bonus": new GameText("+{%_crop_evolution_chance_per_Farming_LV_above_50"),
            "x1": 9,
            "x2": 6,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(5, <ExoticMarketUpgradeModel>{
            "name": new GameText("GENEOLOGY_II"),
            "bonus": new GameText("+{%_crop_evolution_chance_per_Farming_LV_above_100"),
            "x1": 11,
            "x2": 12,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(6, <ExoticMarketUpgradeModel>{
            "name": new GameText("GENEOLOGY_III"),
            "bonus": new GameText("+{%_crop_evolution_chance_per_Farming_LV_above_150"),
            "x1": 13,
            "x2": 20,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(7, <ExoticMarketUpgradeModel>{
            "name": new GameText("GENEOLOGY_IV"),
            "bonus": new GameText("+{%_crop_evolution_chance_per_Farming_LV_above_200"),
            "x1": 15,
            "x2": 28,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(8, <ExoticMarketUpgradeModel>{
            "name": new GameText("GENEOLOGY_V"),
            "bonus": new GameText("+{%_crop_evolution_chance_per_Farming_LV_above_250"),
            "x1": 16,
            "x2": 50,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(9, <ExoticMarketUpgradeModel>{
            "name": new GameText("STABLEROOT_I"),
            "bonus": new GameText("+{%_Land_Rank_EXP_gain_for_all_plots"),
            "x1": 17,
            "x2": 350,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(10, <ExoticMarketUpgradeModel>{
            "name": new GameText("STABLEROOT_II"),
            "bonus": new GameText("+{%_Land_Rank_EXP_gain_for_all_plots"),
            "x1": 18,
            "x2": 250,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(11, <ExoticMarketUpgradeModel>{
            "name": new GameText("STABLEROOT_III"),
            "bonus": new GameText("+{%_Land_Rank_EXP_gain_for_all_plots"),
            "x1": 20,
            "x2": 400,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(12, <ExoticMarketUpgradeModel>{
            "name": new GameText("VIGOUROOT_I"),
            "bonus": new GameText("}x_Land_Rank_EXP_gain_for_all_plots"),
            "x1": 21,
            "x2": 100,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(13, <ExoticMarketUpgradeModel>{
            "name": new GameText("VIGOUROOT_II"),
            "bonus": new GameText("}x_Land_Rank_EXP_gain_for_all_plots"),
            "x1": 23,
            "x2": 130,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(14, <ExoticMarketUpgradeModel>{
            "name": new GameText("PLUMP_DATABASE"),
            "bonus": new GameText("+{%_higher_bonuses_from_the_Land_Rank_Database"),
            "x1": 24,
            "x2": 60,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(15, <ExoticMarketUpgradeModel>{
            "name": new GameText("DATADIGGING"),
            "bonus": new GameText("+$_higher_max_LV_for_5th_column_of_Land_Rank_Database"),
            "x1": 25,
            "x2": 5,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(16, <ExoticMarketUpgradeModel>{
            "name": new GameText("LEGUMIOSO_I"),
            "bonus": new GameText("+{%_Extra_Beans_from_Legumulyte"),
            "x1": 27,
            "x2": 250,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(17, <ExoticMarketUpgradeModel>{
            "name": new GameText("LEGUMIOSO_II"),
            "bonus": new GameText("+{%_Extra_Beans_from_Legumulyte"),
            "x1": 29,
            "x2": 350,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(18, <ExoticMarketUpgradeModel>{
            "name": new GameText("LEGUMIOSO_III"),
            "bonus": new GameText("+{%_Extra_Beans_from_Legumulyte"),
            "x1": 30,
            "x2": 420,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(19, <ExoticMarketUpgradeModel>{
            "name": new GameText("LARGUMES_I"),
            "bonus": new GameText("}x_more_Beans_from_Lugumulyte"),
            "x1": 31,
            "x2": 90,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(20, <ExoticMarketUpgradeModel>{
            "name": new GameText("LARGUMES_II"),
            "bonus": new GameText("}x_more_Beans_from_Lugumulyte"),
            "x1": 32,
            "x2": 130,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(21, <ExoticMarketUpgradeModel>{
            "name": new GameText("FARMER_BRAIN"),
            "bonus": new GameText("+{%_Farming_EXP_gain_on_all_characters"),
            "x1": 33,
            "x2": 300,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(22, <ExoticMarketUpgradeModel>{
            "name": new GameText("FARMER_KNOWHOW"),
            "bonus": new GameText("}x_Farming_EXP_gain_on_all_characters"),
            "x1": 34,
            "x2": 120,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(23, <ExoticMarketUpgradeModel>{
            "name": new GameText("STALK_VALUE_I"),
            "bonus": new GameText("+{%_higher_Crop_Value_max_cap"),
            "x1": 36,
            "x2": 50,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(24, <ExoticMarketUpgradeModel>{
            "name": new GameText("STALK_VALUE_II"),
            "bonus": new GameText("+{%_higher_Crop_Value_max_cap"),
            "x1": 37,
            "x2": 70,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(25, <ExoticMarketUpgradeModel>{
            "name": new GameText("STALK_VALUE_III"),
            "bonus": new GameText("+{%_higher_Crop_Value_max_cap"),
            "x1": 38,
            "x2": 120,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(26, <ExoticMarketUpgradeModel>{
            "name": new GameText("EVERGROW_I"),
            "bonus": new GameText("}x_Overgrowth_Chance_for_all_crops"),
            "x1": 40,
            "x2": 100,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(27, <ExoticMarketUpgradeModel>{
            "name": new GameText("EVERGROW_II"),
            "bonus": new GameText("}x_Overgrowth_Chance_for_all_crops"),
            "x1": 41,
            "x2": 150,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(28, <ExoticMarketUpgradeModel>{
            "name": new GameText("DOUBLE_PETAL_I"),
            "bonus": new GameText("+{%_chance_for_crops_to_be_worth_2x_when_harvested"),
            "x1": 42,
            "x2": 50,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(29, <ExoticMarketUpgradeModel>{
            "name": new GameText("DOUBLE_PETAL_II"),
            "bonus": new GameText("+{%_chance_for_crops_to_be_worth_2x_when_harvested"),
            "x1": 44,
            "x2": 70,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(30, <ExoticMarketUpgradeModel>{
            "name": new GameText("GOGOGROW"),
            "bonus": new GameText("+{%_Growth_Speed_for_all_land_plots"),
            "x1": 45,
            "x2": 50,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(31, <ExoticMarketUpgradeModel>{
            "name": new GameText("BOUNTIFUL_I"),
            "bonus": new GameText("+{%_chance_for_+1_crop_when_fully_grown"),
            "x1": 46,
            "x2": 50,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(32, <ExoticMarketUpgradeModel>{
            "name": new GameText("BOUNTIFUL_II"),
            "bonus": new GameText("+{%_chance_for_+1_crop_when_fully_grown"),
            "x1": 48,
            "x2": 60,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(33, <ExoticMarketUpgradeModel>{
            "name": new GameText("BOUNTIFUL_III"),
            "bonus": new GameText("+{%_chance_for_+1_crop_when_fully_grown"),
            "x1": 50,
            "x2": 70,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(34, <ExoticMarketUpgradeModel>{
            "name": new GameText("BETTER_DAY_I"),
            "bonus": new GameText("+{%_cheaper_Day_Market_upgrades"),
            "x1": 51,
            "x2": 40,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(35, <ExoticMarketUpgradeModel>{
            "name": new GameText("BETTER_DAY_II"),
            "bonus": new GameText("+{%_cheaper_Day_Market_upgrades"),
            "x1": 53,
            "x2": 55,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(36, <ExoticMarketUpgradeModel>{
            "name": new GameText("BETTER_NIGHT_I"),
            "bonus": new GameText("+{%_cheaper_Night_Market_upgrades"),
            "x1": 54,
            "x2": 40,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(37, <ExoticMarketUpgradeModel>{
            "name": new GameText("BETTER_NIGHT_II"),
            "bonus": new GameText("+{%_cheaper_Night_Market_upgrades"),
            "x1": 56,
            "x2": 55,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(38, <ExoticMarketUpgradeModel>{
            "name": new GameText("BETTER_EXOTIC"),
            "bonus": new GameText("+{%_extra_LVs_when_buying_Exotic_Upgrades"),
            "x1": 58,
            "x2": 70,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(39, <ExoticMarketUpgradeModel>{
            "name": new GameText("FREEXOTIC"),
            "bonus": new GameText("+{%_chance_to_save_a_purchase_when_buying_Exotic"),
            "x1": 60,
            "x2": 30,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(40, <ExoticMarketUpgradeModel>{
            "name": new GameText("SCIENTERRIFIC"),
            "bonus": new GameText("+{%_higher_bonuses_from_Crop_Scientist"),
            "x1": 62,
            "x2": 20,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(41, <ExoticMarketUpgradeModel>{
            "name": new GameText("BRIAR_PATCH"),
            "bonus": new GameText("+{%_Total_Damage_@_(Not_Farming_Related)"),
            "x1": 64,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(42, <ExoticMarketUpgradeModel>{
            "name": new GameText("GRAVEL_POUND"),
            "bonus": new GameText("}x_Total_Spelunking_POW_@_(Not_Farming_Related)"),
            "x1": 66,
            "x2": 300,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(43, <ExoticMarketUpgradeModel>{
            "name": new GameText("SAP_SURGE"),
            "bonus": new GameText("}x_Amber_found_in_Spelunking_@_(Not_Farming_Related)"),
            "x1": 67,
            "x2": 500,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(44, <ExoticMarketUpgradeModel>{
            "name": new GameText("4_LEAF_CLOVER"),
            "bonus": new GameText("+{%_Palette_Luck_in_Gaming_@_(Not_Farming_Related)"),
            "x1": 69,
            "x2": 150,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(45, <ExoticMarketUpgradeModel>{
            "name": new GameText("5_LEAF_CLOVER"),
            "bonus": new GameText("}x_Artifact_Find_Chance_@_(Not_Farming_Related)"),
            "x1": 79,
            "x2": 30,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(46, <ExoticMarketUpgradeModel>{
            "name": new GameText("BUD_COURIER"),
            "bonus": new GameText("+{%_chance_for_2x_Snail_Mail_@_(Not_Farming_Related)"),
            "x1": 71,
            "x2": 35,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(47, <ExoticMarketUpgradeModel>{
            "name": new GameText("STUDIOUS_SPORE"),
            "bonus": new GameText("+{%_Spelunking_EXP_Gain_@_(Not_Farming_Related)"),
            "x1": 73,
            "x2": 200,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(48, <ExoticMarketUpgradeModel>{
            "name": new GameText("PRISMA_PETAL"),
            "bonus": new GameText("+{%_Prisma_Bubble_Bonus_@_(Not_Farming_Related)"),
            "x1": 75,
            "x2": 2,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(49, <ExoticMarketUpgradeModel>{
            "name": new GameText("EXALTED_ELDOU"),
            "bonus": new GameText("+{%_Exalted_Stamp_Bonus_@_(Not_Farming_Related)"),
            "x1": 77,
            "x2": 2,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(50, <ExoticMarketUpgradeModel>{
            "name": new GameText("INTELLEAF"),
            "bonus": new GameText("+{%_Class_EXP_@_(Not_Farming_Related)"),
            "x1": 78,
            "x2": 300,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(51, <ExoticMarketUpgradeModel>{
            "name": new GameText("GRAPEVINE"),
            "bonus": new GameText("}x_Villager_EXP_gain_@_(Not_Farming_Related)"),
            "x1": 81,
            "x2": 70,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(52, <ExoticMarketUpgradeModel>{
            "name": new GameText("HOLLOW_TRUNK"),
            "bonus": new GameText("}x_Jar_Collectibles_Chance_@_(Not_Farming_Related)"),
            "x1": 83,
            "x2": 200,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(53, <ExoticMarketUpgradeModel>{
            "name": new GameText("BONEMEAL_SOIL"),
            "bonus": new GameText("+{%_Deathbringer_Bones_@_(Not_Farming_Related)"),
            "x1": 85,
            "x2": 160,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(54, <ExoticMarketUpgradeModel>{
            "name": new GameText("FORCE_OF_NAUTRE"),
            "bonus": new GameText("+{%_Windwalker_Dust_@_(Not_Farming_Related)"),
            "x1": 86,
            "x2": 160,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(55, <ExoticMarketUpgradeModel>{
            "name": new GameText("PURPLE_GRASS"),
            "bonus": new GameText("+{%_Arcane_Cultist_Tachyons_@_(Not_Farming_Related)"),
            "x1": 87,
            "x2": 160,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(56, <ExoticMarketUpgradeModel>{
            "name": new GameText("POTENT_HEMLOCK"),
            "bonus": new GameText("+{%_Kill_per_Kill_@_(Not_Farming_Related)"),
            "x1": 88,
            "x2": 35,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(57, <ExoticMarketUpgradeModel>{
            "name": new GameText("GOLD_FIGLEAF"),
            "bonus": new GameText("+{%_Gold_Balls_gained_in_Arcade_@_(Not_Farming_Related)"),
            "x1": 89,
            "x2": 10,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(58, <ExoticMarketUpgradeModel>{
            "name": new GameText("SNAPEGRASS"),
            "bonus": new GameText("}x_Jade_Gain_in_Sneaking_@_(Not_Farming_Related)"),
            "x1": 91,
            "x2": 1500,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(59, <ExoticMarketUpgradeModel>{
            "name": new GameText("POMMELION_SEED"),
            "bonus": new GameText("+{%_Drop_Rate_@_(Not_Farming_Related)"),
            "x1": 92,
            "x2": 25,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(60, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 93,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(61, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 94,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(62, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 95,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(63, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 96,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(64, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 97,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(65, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 98,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(66, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 99,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(67, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 100,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(68, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 101,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(69, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 102,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(70, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 104,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(71, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 106,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(72, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 108,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(73, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 110,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(74, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 112,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(75, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 113,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(76, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 114,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(77, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 116,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(78, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 118,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(79, <ExoticMarketUpgradeModel>{
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "x1": 119,
            "x2": 1,
            "x3": 0,
            "x4": 2
        })    
]
}
