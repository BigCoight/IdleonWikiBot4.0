import { ConstructionShrineModel } from '../model/constructionShrineModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class ConstructionShrineBase { constructor(public index: number, public data: ConstructionShrineModel) { } }



export const initConstructionShrineRepo = () => {
    return [    
        new ConstructionShrineBase(0, <ConstructionShrineModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 9,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "down",
                "formula": ""
            },
            "name": new GameText("Woodular_Shrine"),
            "desc": new GameText("Boosts_Total_Damage_of_players_on_this_map_by_+{%._@_AFK_Time_to_next_Lv:_@_}"),
            "baseBonus": 12,
            "increment": 3,
            "misc": 0
        }),
        new ConstructionShrineBase(1, <ConstructionShrineModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 9,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "down",
                "formula": ""
            },
            "name": new GameText("Isaccian_Shrine"),
            "desc": new GameText("Boosts_Max_HP_and_DEF_of_players_on_this_map_by_+{%._@_AFK_Time_to_next_Lv:_@_}"),
            "baseBonus": 12,
            "increment": 3,
            "misc": 0
        }),
        new ConstructionShrineBase(2, <ConstructionShrineModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 16,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "down",
                "formula": ""
            },
            "name": new GameText("Crystal_Shrine"),
            "desc": new GameText("Boosts_the_Lv_Up_Rate_of_all_Shrines_on_this_map_by_+{%._@_AFK_Time_to_next_Lv:_@_}"),
            "baseBonus": 20,
            "increment": 4,
            "misc": 0
        }),
        new ConstructionShrineBase(3, <ConstructionShrineModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 8,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "down",
                "formula": ""
            },
            "name": new GameText("Pantheon_Shrine"),
            "desc": new GameText("Boosts_Carry_Capacity_of_players_on_this_map_by_+{%._@_AFK_Time_to_next_Lv:_@_}"),
            "baseBonus": 10,
            "increment": 2,
            "misc": 0
        }),
        new ConstructionShrineBase(4, <ConstructionShrineModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 12,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "down",
                "formula": ""
            },
            "name": new GameText("Clover_Shrine"),
            "desc": new GameText("Boosts_Drop_Rate_of_players_on_this_map_by_+{%._@_AFK_Time_to_next_Lv:_@_}"),
            "baseBonus": 15,
            "increment": 3,
            "misc": 0
        }),
        new ConstructionShrineBase(5, <ConstructionShrineModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "down",
                "formula": ""
            },
            "name": new GameText("Summereading_Shrine"),
            "desc": new GameText("Boosts_ALL_Exp_Gain_of_players_on_this_map_by_+{%._@_AFK_Time_to_next_Lv:_@_}"),
            "baseBonus": 6,
            "increment": 1,
            "misc": 0
        }),
        new ConstructionShrineBase(6, <ConstructionShrineModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7.5,
                "base": 42.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "down",
                "formula": ""
            },
            "name": new GameText("Crescent_Shrine"),
            "desc": new GameText("Boosts_Crystal_and_Giant_Spawn_chance_on_this_map_by_+{%._@_AFK_Time_to_next_Lv:_@_}"),
            "baseBonus": 50,
            "increment": 7.5,
            "misc": 0
        }),
        new ConstructionShrineBase(7, <ConstructionShrineModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 4,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "down",
                "formula": ""
            },
            "name": new GameText("Undead_Shrine"),
            "desc": new GameText("Boosts_Respawn_Rate_of_monsters_on_this_map_by_+{%._@_AFK_Time_to_next_Lv:_@_}"),
            "baseBonus": 5,
            "increment": 1,
            "misc": 0
        }),
        new ConstructionShrineBase(8, <ConstructionShrineModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 0.9,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "down",
                "formula": ""
            },
            "name": new GameText("Primordial_Shrine"),
            "desc": new GameText("Boosts_AFK_Gain_Rate_on_this_map_by_+{%._@_AFK_Time_to_next_Lv:_@_}"),
            "baseBonus": 1,
            "increment": 0.1,
            "misc": 0
        })    
]
}
