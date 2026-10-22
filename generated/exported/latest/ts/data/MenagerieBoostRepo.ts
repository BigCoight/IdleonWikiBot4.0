import { GameText } from '../model/gameText';
import { MenagerieBoostModel } from '../model/menagerieBoostModel';

export class MenagerieBoostBase { constructor(public index: number, public data: MenagerieBoostModel) { } }



export const initMenagerieBoostRepo = () => {
    return [    
        new MenagerieBoostBase(0, <MenagerieBoostModel>{
            "position": 0,
            "text": new GameText("+{_more_Menagerie_Missions"),
            "perLevel": 1,
            "rank": 1,
            "growth": 2.1,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(0, 1.5)) * pow(max(1.45, 2.25 + 0 / 4 * (0 - 0.15)), 0) * pow(2.1, L))",
            "firstCost": 5
        }),
        new MenagerieBoostBase(1, <MenagerieBoostModel>{
            "position": 1,
            "text": new GameText("Each_Menagerie_Rank_boosts_Lumi/hr_by_+{%"),
            "perLevel": 25,
            "rank": 2,
            "growth": 2.1,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(1, 1.5)) * pow(max(1.45, 2.25 + 1 / 4 * (0 - 0.15)), 1) * pow(2.1, L))",
            "firstCost": 13
        }),
        new MenagerieBoostBase(2, <MenagerieBoostModel>{
            "position": 2,
            "text": new GameText("+{_Black_Stars_to_use_in_your_Gaming_Palette"),
            "perLevel": 1,
            "rank": 3,
            "growth": 22.8,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(2, 1.5)) * pow(max(1.45, 2.25 + 2 / 4 * (0 - 0.15)), 2) * pow(22.8, L))",
            "firstCost": 37
        }),
        new MenagerieBoostBase(3, <MenagerieBoostModel>{
            "position": 3,
            "text": new GameText("}x_Research_EXP_gains"),
            "perLevel": 10,
            "rank": 4,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(3, 1.5)) * pow(max(1.45, 2.25 + 3 / 4 * (0 - 0.15)), 3) * pow(1.3, L))",
            "firstCost": 100
        }),
        new MenagerieBoostBase(4, <MenagerieBoostModel>{
            "position": 4,
            "text": new GameText("}x_Cooking_Speed"),
            "perLevel": 500,
            "rank": 5,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(4, 1.5)) * pow(max(1.45, 2.25 + 4 / 4 * (0 - 0.15)), 4) * pow(1.3, L))",
            "firstCost": 253
        }),
        new MenagerieBoostBase(5, <MenagerieBoostModel>{
            "position": 5,
            "text": new GameText("+{_Max_LV_for_all_Shrines_in_Construction"),
            "perLevel": 10,
            "rank": 6,
            "growth": 22.8,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(5, 1.5)) * pow(max(1.45, 2.25 + 5 / 4 * (0 - 0.15)), 5) * pow(22.8, L))",
            "firstCost": 604
        }),
        new MenagerieBoostBase(6, <MenagerieBoostModel>{
            "position": 6,
            "text": new GameText("+{_Organic_Labels_to_use_in_the_Exotic_Market"),
            "perLevel": 1,
            "rank": 8,
            "growth": 3.5,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(6, 1.5)) * pow(max(1.45, 2.25 + 6 / 4 * (0 - 0.15)), 6) * pow(3.5, L))",
            "firstCost": 1358
        }),
        new MenagerieBoostBase(7, <MenagerieBoostModel>{
            "position": 7,
            "text": new GameText("}x_cheaper_summoning_upgrades_per_50_upg_LVs"),
            "perLevel": 100,
            "rank": 10,
            "growth": 2.1,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(7, 1.5)) * pow(max(1.45, 2.25 + 7 / 4 * (0 - 0.15)), 7) * pow(2.1, L))",
            "firstCost": 2881
        }),
        new MenagerieBoostBase(8, <MenagerieBoostModel>{
            "position": 8,
            "text": new GameText("+{_Minehead_Upgrade_Doublers"),
            "perLevel": 1,
            "rank": 12,
            "growth": 35,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(8, 1.5)) * pow(max(1.45, 2.25 + 8 / 4 * (0 - 0.15)), 8) * pow(35, L))",
            "firstCost": 5776
        }),
        new MenagerieBoostBase(9, <MenagerieBoostModel>{
            "position": 9,
            "text": new GameText("}x_extra_value_for_all_Sailing_Treasure"),
            "perLevel": 20,
            "rank": 14,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(9, 1.5)) * pow(max(1.45, 2.25 + 9 / 4 * (0 - 0.15)), 9) * pow(1.3, L))",
            "firstCost": 10954
        }),
        new MenagerieBoostBase(10, <MenagerieBoostModel>{
            "position": 10,
            "text": new GameText("+{_Sushi_Station_Upgrade_Doublers"),
            "perLevel": 1,
            "rank": 16,
            "growth": 35,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(10, 1.5)) * pow(max(1.45, 2.25 + 10 / 4 * (0 - 0.15)), 10) * pow(35, L))",
            "firstCost": 19668
        }),
        new MenagerieBoostBase(11, <MenagerieBoostModel>{
            "position": 11,
            "text": new GameText("}x_Forge_Speed_all_the_way_back_in_World_1"),
            "perLevel": 75,
            "rank": 18,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(11, 1.5)) * pow(max(1.45, 2.25 + 11 / 4 * (0 - 0.15)), 11) * pow(1.3, L))",
            "firstCost": 33448
        }),
        new MenagerieBoostBase(12, <MenagerieBoostModel>{
            "position": 12,
            "text": new GameText("+{_Jelly_Operator_Upgrade_Doublers"),
            "perLevel": 1,
            "rank": 20,
            "growth": 35,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(12, 1.5)) * pow(max(1.45, 2.25 + 12 / 4 * (0 - 0.15)), 12) * pow(35, L))",
            "firstCost": 53873
        }),
        new MenagerieBoostBase(13, <MenagerieBoostModel>{
            "position": 13,
            "text": new GameText("All_Shiny_Critters_are_worth_}x_more"),
            "perLevel": 100,
            "rank": 22,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(13, 1.5)) * pow(max(1.45, 2.25 + 13 / 4 * (0 - 0.15)), 13) * pow(1.3, L))",
            "firstCost": 82151
        }),
        new MenagerieBoostBase(14, <MenagerieBoostModel>{
            "position": 14,
            "text": new GameText("}x_all_Summoning_Essence_gain"),
            "perLevel": 25,
            "rank": 24,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(14, 1.5)) * pow(max(1.45, 2.25 + 14 / 4 * (0 - 0.15)), 14) * pow(1.3, L))",
            "firstCost": 118531
        }),
        new MenagerieBoostBase(15, <MenagerieBoostModel>{
            "position": 15,
            "text": new GameText("Slow_Roast_Wiz_starts_at_{_sec_every_wave"),
            "perLevel": 600,
            "rank": 26,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(15, 1.5)) * pow(max(1.45, 2.25 + 15 / 4 * (0 - 0.15)), 15) * pow(1.3, L))",
            "firstCost": 161678
        }),
        new MenagerieBoostBase(16, <MenagerieBoostModel>{
            "position": 16,
            "text": new GameText("Orion's_first_upgrade_is_}x_cheaper"),
            "perLevel": 500,
            "rank": 28,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(16, 1.5)) * pow(max(1.45, 2.25 + 16 / 4 * (0 - 0.15)), 16) * pow(1.3, L))",
            "firstCost": 208253
        }),
        new MenagerieBoostBase(17, <MenagerieBoostModel>{
            "position": 17,
            "text": new GameText("+{_Max_LVs_for_all_Atoms"),
            "perLevel": 1,
            "rank": 30,
            "growth": 22.8,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(17, 1.5)) * pow(max(1.45, 2.25 + 17 / 4 * (0 - 0.15)), 17) * pow(22.8, L))",
            "firstCost": 252984
        }),
        new MenagerieBoostBase(18, <MenagerieBoostModel>{
            "position": 18,
            "text": new GameText("Poppy's_first_upgrade_is_}x_cheaper"),
            "perLevel": 400,
            "rank": 32,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(18, 1.5)) * pow(max(1.45, 2.25 + 18 / 4 * (0 - 0.15)), 18) * pow(1.3, L))",
            "firstCost": 289402
        }),
        new MenagerieBoostBase(19, <MenagerieBoostModel>{
            "position": 19,
            "text": new GameText("}x_Land_Rank_EXP_for_all_Farming_Plots"),
            "perLevel": 50,
            "rank": 34,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(19, 1.5)) * pow(max(1.45, 2.25 + 19 / 4 * (0 - 0.15)), 19) * pow(1.3, L))",
            "firstCost": 311226
        }),
        new MenagerieBoostBase(20, <MenagerieBoostModel>{
            "position": 20,
            "text": new GameText("Bubba's_first_upgrade_is_}x_cheaper"),
            "perLevel": 300,
            "rank": 36,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(20, 1.5)) * pow(max(1.45, 2.25 + 20 / 4 * (0 - 0.15)), 20) * pow(1.3, L))",
            "firstCost": 314046
        }),
        new MenagerieBoostBase(21, <MenagerieBoostModel>{
            "position": 21,
            "text": new GameText("}x_Cooking_Mastery_EXP_gains"),
            "perLevel": 1,
            "rank": 38,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(21, 1.5)) * pow(max(1.45, 2.25 + 21 / 4 * (0 - 0.15)), 21) * pow(1.3, L))",
            "firstCost": 296715
        }),
        new MenagerieBoostBase(22, <MenagerieBoostModel>{
            "position": 22,
            "text": new GameText("}x_Spelunking_POW"),
            "perLevel": 25,
            "rank": 40,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(22, 1.5)) * pow(max(1.45, 2.25 + 22 / 4 * (0 - 0.15)), 22) * pow(1.3, L))",
            "firstCost": 383954
        }),
        new MenagerieBoostBase(23, <MenagerieBoostModel>{
            "position": 23,
            "text": new GameText("}x_Class_EXP_gain"),
            "perLevel": 5,
            "rank": 42,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(23, 1.5)) * pow(max(1.45, 2.25 + 23 / 4 * (0 - 0.15)), 23) * pow(1.3, L))",
            "firstCost": 593347
        }),
        new MenagerieBoostBase(24, <MenagerieBoostModel>{
            "position": 24,
            "text": new GameText("}x_Drop_Rate"),
            "perLevel": 1,
            "rank": 44,
            "growth": 1.3,
            "costFormula": "jsround(3 * L + pow(L, 1.5) + (5 + pow(24, 1.5)) * pow(max(1.45, 2.25 + 24 / 4 * (0 - 0.15)), 24) * pow(1.3, L))",
            "firstCost": 914610
        })    
]
}
