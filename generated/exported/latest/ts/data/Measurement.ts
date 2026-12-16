import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { MeasurementRowModel } from '../model/measurementRowModel';
import { RulePriceModel } from '../model/rulePriceModel';

export class MeasurementRowBase { constructor(public index: number, public data: MeasurementRowModel) { } }



export const initMeasurement = () => {
    return [    
        new MeasurementRowBase(0, <MeasurementRowModel>{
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
            "costResource": 3,
            "baseBonus": 45,
            "approachesCap": true,
            "stat": new GameText("TOME_SCORE"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(1, <MeasurementRowModel>{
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
            "costResource": 10,
            "baseBonus": 2,
            "approachesCap": false,
            "stat": new GameText("ALL_SKILL_LV"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(2, <MeasurementRowModel>{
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
            "costResource": 4,
            "baseBonus": 10,
            "approachesCap": false,
            "stat": new GameText("DEATHNOTE_PTS"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(3, <MeasurementRowModel>{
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
            "costResource": 12,
            "baseBonus": 6,
            "approachesCap": false,
            "stat": new GameText("SLAB_ITEMS"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(4, <MeasurementRowModel>{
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
            "costResource": 14,
            "baseBonus": 80,
            "approachesCap": true,
            "stat": new GameText("CROPS_FOUND"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(5, <MeasurementRowModel>{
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
            "costResource": 5,
            "baseBonus": 11,
            "approachesCap": false,
            "stat": new GameText("HIGHEST_DMG"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(6, <MeasurementRowModel>{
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
            "costResource": 16,
            "baseBonus": 13,
            "approachesCap": false,
            "stat": new GameText("ACCOUNT_LV"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(7, <MeasurementRowModel>{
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
            "costResource": 6,
            "baseBonus": 60,
            "approachesCap": true,
            "stat": new GameText("SLAB_ITEMS"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(8, <MeasurementRowModel>{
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
            "costResource": 17,
            "baseBonus": 30,
            "approachesCap": false,
            "stat": new GameText("TOME_SCORE"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(9, <MeasurementRowModel>{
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
            "costResource": 7,
            "baseBonus": 40,
            "approachesCap": true,
            "stat": new GameText("GLOOMIE_KILLS"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(10, <MeasurementRowModel>{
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
            "costResource": 20,
            "baseBonus": 10,
            "approachesCap": false,
            "stat": new GameText("STUDIES_DONE"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(11, <MeasurementRowModel>{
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
            "costResource": 21,
            "baseBonus": 5,
            "approachesCap": true,
            "stat": new GameText("ALL_SKILL_LV"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(12, <MeasurementRowModel>{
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
            "costResource": 23,
            "baseBonus": 30,
            "approachesCap": true,
            "stat": new GameText("ACCOUNT_LV"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(13, <MeasurementRowModel>{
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
            "costResource": 24,
            "baseBonus": 10,
            "approachesCap": true,
            "stat": new GameText("DEATHNOTE_PTS"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(14, <MeasurementRowModel>{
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
            "costResource": 26,
            "baseBonus": 18,
            "approachesCap": false,
            "stat": new GameText("HIGHEST_DMG"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(15, <MeasurementRowModel>{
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
            "costResource": 29,
            "baseBonus": 50,
            "approachesCap": true,
            "stat": new GameText("GOLEM_KILLS"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MeasurementRowBase(16, <MeasurementRowModel>{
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
            "costResource": 30,
            "baseBonus": 10,
            "approachesCap": true,
            "stat": new GameText("SLAB_ITEMS"),
            "cost": {
                "fact": "measurement_cost_rule",
                "rule": "MeasurementCost",
                "arguments": [
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        })    
]
}
