import { GameText } from '../model/gameText';
import { HoleMeasurementModel } from '../model/holeMeasurementModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class HoleMeasurementBase { constructor(public index: number, public data: HoleMeasurementModel) { } }



export const initHoleMeasurementRepo = () => {
    return [    
        new HoleMeasurementBase(0, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 45,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 0,
            "description": new GameText("+{%_VILLAGER|EXP_GAIN"),
            "statIndex": 3,
            "stat": new GameText("TOME_SCORE"),
            "costResource": 3,
            "baseBonus": 45,
            "approachesCap": true
        }),
        new HoleMeasurementBase(1, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 1,
            "description": new GameText("+{%_BRAVERY|SWORD_MAX_DMG"),
            "statIndex": 4,
            "stat": new GameText("ALL_SKILL_LV"),
            "costResource": 10,
            "baseBonus": 2,
            "approachesCap": false
        }),
        new HoleMeasurementBase(2, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 2,
            "description": new GameText("+{%_BELL_RING|访_PING_RATE"),
            "statIndex": 6,
            "stat": new GameText("DEATHNOTE_PTS"),
            "costResource": 4,
            "baseBonus": 10,
            "approachesCap": false
        }),
        new HoleMeasurementBase(3, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 3,
            "description": new GameText("+{%_HARP|NOTE_GAIN"),
            "statIndex": 8,
            "stat": new GameText("SLAB_ITEMS"),
            "costResource": 12,
            "baseBonus": 6,
            "approachesCap": false
        }),
        new HoleMeasurementBase(4, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 80,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 4,
            "description": new GameText("+{%_DAILY|LAMP_WISHES"),
            "statIndex": 1,
            "stat": new GameText("CROPS_FOUND"),
            "costResource": 14,
            "baseBonus": 80,
            "approachesCap": true
        }),
        new HoleMeasurementBase(5, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 11,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 5,
            "description": new GameText("+{%_BUCKET|FILL_RATE"),
            "statIndex": 7,
            "stat": new GameText("HIGHEST_DMG"),
            "costResource": 5,
            "baseBonus": 11,
            "approachesCap": false
        }),
        new HoleMeasurementBase(6, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 13,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 6,
            "description": new GameText("+{%_HARP|STRING_EXP"),
            "statIndex": 2,
            "stat": new GameText("ACCOUNT_LV"),
            "costResource": 16,
            "baseBonus": 13,
            "approachesCap": false
        }),
        new HoleMeasurementBase(7, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 7,
            "description": new GameText("+{%_VILLAGER|EXP_GAIN"),
            "statIndex": 8,
            "stat": new GameText("SLAB_ITEMS"),
            "costResource": 6,
            "baseBonus": 60,
            "approachesCap": true
        }),
        new HoleMeasurementBase(8, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 8,
            "description": new GameText("+{%_HARP|NOTE_GAIN"),
            "statIndex": 3,
            "stat": new GameText("TOME_SCORE"),
            "costResource": 17,
            "baseBonus": 30,
            "approachesCap": false
        }),
        new HoleMeasurementBase(9, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 9,
            "description": new GameText("+{%_MULTIKILL|PER_TIER"),
            "statIndex": 0,
            "stat": new GameText("GLOOMIE_KILLS"),
            "costResource": 7,
            "baseBonus": 40,
            "approachesCap": true
        }),
        new HoleMeasurementBase(10, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 10,
            "description": new GameText("+{%_RUPIE|VALUE"),
            "statIndex": 9,
            "stat": new GameText("STUDIES_DONE"),
            "costResource": 20,
            "baseBonus": 10,
            "approachesCap": false
        }),
        new HoleMeasurementBase(11, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 11,
            "description": new GameText("+{%_MONUMENT|AFK_RATE"),
            "statIndex": 4,
            "stat": new GameText("ALL_SKILL_LV"),
            "costResource": 21,
            "baseBonus": 5,
            "approachesCap": true
        }),
        new HoleMeasurementBase(12, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 12,
            "description": new GameText("+{%_JAR|PRODUCE_SPD"),
            "statIndex": 2,
            "stat": new GameText("ACCOUNT_LV"),
            "costResource": 23,
            "baseBonus": 30,
            "approachesCap": true
        }),
        new HoleMeasurementBase(13, <HoleMeasurementModel>{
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
            "index": 13,
            "description": new GameText("+{%_GAMBIT|POINTS"),
            "statIndex": 6,
            "stat": new GameText("DEATHNOTE_PTS"),
            "costResource": 24,
            "baseBonus": 10,
            "approachesCap": true
        }),
        new HoleMeasurementBase(14, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 18,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 14,
            "description": new GameText("+{%_RUPIE|VALUE"),
            "statIndex": 7,
            "stat": new GameText("HIGHEST_DMG"),
            "costResource": 26,
            "baseBonus": 18,
            "approachesCap": false
        }),
        new HoleMeasurementBase(15, <HoleMeasurementModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 15,
            "description": new GameText("+{%_DROP|RATE"),
            "statIndex": 10,
            "stat": new GameText("GOLEM_KILLS"),
            "costResource": 29,
            "baseBonus": 50,
            "approachesCap": true
        }),
        new HoleMeasurementBase(16, <HoleMeasurementModel>{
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
            "index": 16,
            "description": new GameText("+{%_FOUNTAIN|COINS_VALUE"),
            "statIndex": 8,
            "stat": new GameText("SLAB_ITEMS"),
            "costResource": 30,
            "baseBonus": 10,
            "approachesCap": true
        })    
]
}
