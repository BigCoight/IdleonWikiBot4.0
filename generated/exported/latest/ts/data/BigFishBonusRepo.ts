import { BigFishBonusModel } from '../model/bigFishBonusModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class BigFishBonusBase { constructor(public index: number, public data: BigFishBonusModel) { } }



export const initBigFishBonusRepo = () => {
    return [    
        new BigFishBonusBase(0, <BigFishBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Advice_on_Life_and_Death"),
            "description": new GameText("Well_uhh_dying_is_bad._@_+{%_faster_W7_mob_respawn_rate"),
            "maxBonus": 10,
            "costExponent": 26
        }),
        new BigFishBonusBase(1, <BigFishBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 8,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Advice_on_Being_Tired"),
            "description": new GameText("It_feels_better_to_not_be._@_+{%_Max_Stamina_in_Spelunking"),
            "maxBonus": 8,
            "costExponent": 29
        }),
        new BigFishBonusBase(2, <BigFishBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Advice_on_Sleeping"),
            "description": new GameText("Don't_do_it_while_awake._@_+{%_Spelunking_AFK_Gains"),
            "maxBonus": 20,
            "costExponent": 31
        }),
        new BigFishBonusBase(3, <BigFishBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Advice_on_Murder_One"),
            "description": new GameText("Only_do_it_in_video_games._@_+{%_Kill_per_Kill_in_W7"),
            "maxBonus": 10,
            "costExponent": 33
        }),
        new BigFishBonusBase(4, <BigFishBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Advice_on_Being_Smart"),
            "description": new GameText("Use_100%_of_your_brain._@_}x_Class_EXP_Gain"),
            "maxBonus": 25,
            "costExponent": 35
        }),
        new BigFishBonusBase(5, <BigFishBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Advice_on_Materialism"),
            "description": new GameText("Two_things_better_than_one_tbh._@_+{%_Double_Gold_Food_drop_chance"),
            "maxBonus": 10,
            "costExponent": 38
        }),
        new BigFishBonusBase(6, <BigFishBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Advice_on_Settlement"),
            "description": new GameText("Clear_mobs_build_outpost_ez._@_+{%_extra_mob_clear_for_Royal_Guardian"),
            "maxBonus": 15,
            "costExponent": 41
        })    
]
}
