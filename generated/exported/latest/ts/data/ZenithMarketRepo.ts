import { GameText } from '../model/gameText';
import { ZenithMarketModel } from '../model/zenithMarketModel';

export class ZenithMarketBase { constructor(public index: number, public data: ZenithMarketModel) { } }



export const initZenithMarketRepo = () => {
    return [    
        new ZenithMarketBase(0, <ZenithMarketModel>{
            "name": new GameText("TRUE_ZEN"),
            "unlockCost": 1,
            "costExponent": 1.14,
            "maxLevel": 250,
            "bonusPerLevel": 2,
            "filler": 1,
            "description": new GameText("}x_higher_bonuses_from_Zenith_Statues")
        }),
        new ZenithMarketBase(1, <ZenithMarketModel>{
            "name": new GameText("KRUK_BUBBLES"),
            "unlockCost": 2,
            "costExponent": 6,
            "maxLevel": 5,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("Adds_a_new_bubble_for_Kattlekruk_to_boost!")
        }),
        new ZenithMarketBase(2, <ZenithMarketModel>{
            "name": new GameText("LAMP_BOOST"),
            "unlockCost": 5,
            "costExponent": 1.09,
            "maxLevel": 200,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("}x_higher_bonuses_from_The_Lamp_in_Caverns")
        }),
        new ZenithMarketBase(3, <ZenithMarketModel>{
            "name": new GameText("DOUBLE_CLUSTER"),
            "unlockCost": 8,
            "costExponent": 1.17,
            "maxLevel": 100,
            "bonusPerLevel": 5,
            "filler": 1,
            "description": new GameText("+{%_chance_for_a_Double_Zenith_Cluster_drop")
        }),
        new ZenithMarketBase(4, <ZenithMarketModel>{
            "name": new GameText("BUBBLE_BOOST"),
            "unlockCost": 15,
            "costExponent": 1.5,
            "maxLevel": 25,
            "bonusPerLevel": 2,
            "filler": 1,
            "description": new GameText("+{_daily_LVs_for_all_Kattlekruk_bubbles")
        }),
        new ZenithMarketBase(5, <ZenithMarketModel>{
            "name": new GameText("SUPER_DUPERS"),
            "unlockCost": 50,
            "costExponent": 1.7,
            "maxLevel": 25,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("Super_Talents_get_+{_more_LVs")
        }),
        new ZenithMarketBase(6, <ZenithMarketModel>{
            "name": new GameText("MOST_GRANDIOSE"),
            "unlockCost": 250,
            "costExponent": 1.25,
            "maxLevel": 50,
            "bonusPerLevel": 4,
            "filler": 1,
            "description": new GameText("}x_Grand_Discovery_Chance_in_Spelunking")
        }),
        new ZenithMarketBase(7, <ZenithMarketModel>{
            "name": new GameText("GIGA_SYMBOLS"),
            "unlockCost": 1000,
            "costExponent": 1.15,
            "maxLevel": 100,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("}x_Sneaking_Symbol_success_chance")
        }),
        new ZenithMarketBase(8, <ZenithMarketModel>{
            "name": new GameText("WOOZLE_WUZZLE"),
            "unlockCost": 5000,
            "costExponent": 1.125,
            "maxLevel": 30,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("+{%_EXP_Gain_for_the_Research_skill!")
        }),
        new ZenithMarketBase(9, <ZenithMarketModel>{
            "name": new GameText("CLASSY_GOGO"),
            "unlockCost": 10000,
            "costExponent": 1.115,
            "maxLevel": 100,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("}x_Class_EXP_gain")
        }),
        new ZenithMarketBase(10, <ZenithMarketModel>{
            "name": new GameText("KINGDOMERCIAL"),
            "unlockCost": 25000,
            "costExponent": 1.41,
            "maxLevel": 100,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("}x_Resource_gains_for_Royal_Guardian")
        })    
]
}
