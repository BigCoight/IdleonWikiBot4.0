import { ArmoryOutpostingModel } from '../model/armoryOutpostingModel';
import { ArmoryRankExpRowsModel } from '../model/armoryRankExpRowsModel';
import { ArmoryRankLineModel } from '../model/armoryRankLineModel';
import { ArmoryUnitsModel } from '../model/armoryUnitsModel';
import { RoyalArmoryRulesRowModel } from '../model/royalArmoryRulesRowModel';

export class RoyalArmoryRulesRowBase { constructor(public index: number, public data: RoyalArmoryRulesRowModel) { } }



export const initRoyalArmoryRules = () => {
    return [    
        new RoyalArmoryRulesRowBase(0, <RoyalArmoryRulesRowModel>{
            "rows": [
                0,
                1,
                17,
                18,
                19,
                21,
                23,
                37,
                39,
                40,
                41,
                42,
                44,
                50,
                51,
                52,
                53,
                68,
                71,
                79
            ],
            "ranges": [
                [
                    20,
                    26
                ],
                [
                    60,
                    67
                ]
            ],
            "units": {
                "kinds": [
                    "Commander",
                    "Knight",
                    "Priest"
                ],
                "kindByLevel": [
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    1,
                    1,
                    1,
                    1,
                    1,
                    1,
                    0,
                    0,
                    0,
                    1,
                    1,
                    1,
                    1,
                    0,
                    2,
                    2,
                    2,
                    1,
                    2,
                    2,
                    2,
                    2,
                    2,
                    2,
                    2,
                    0,
                    1,
                    2,
                    2
                ],
                "worldByLevel": [
                    1,
                    2,
                    1,
                    2,
                    1,
                    2,
                    3,
                    1,
                    2,
                    3,
                    1,
                    2,
                    3,
                    3,
                    4,
                    3,
                    4,
                    1,
                    2,
                    3,
                    4,
                    1,
                    2,
                    3,
                    4,
                    1,
                    2,
                    3,
                    4,
                    1,
                    2,
                    3,
                    4,
                    4,
                    4,
                    4
                ],
                "allRecruited": 36
            },
            "outposting": {
                "names": [
                    "Construction Build Rate",
                    "Research EXP Gain",
                    "Spelunking Stamina Regen",
                    "Minehead Currency Gain"
                ],
                "most": [
                    10,
                    2,
                    1,
                    4
                ],
                "outpostsOffset": 6,
                "half": 40
            },
            "rankLine": {
                "text": "_@_You_now_get_+1_additional_PTS_every_X_Ranks",
                "stepFrom": 11
            },
            "rankExpRows": {
                "first": 20,
                "rate": [
                    0,
                    0,
                    1,
                    1,
                    2,
                    3,
                    4
                ]
            },
            "rateUnits": [
                1,
                3,
                5,
                6,
                7
            ],
            "unitRows": {
                "1": 20,
                "3": 22,
                "5": 24,
                "6": 25,
                "7": 26
            },
            "peacetimeRate": 3,
            "peacetimeDivisor": 2,
            "workerBase": 50,
            "guardBase": 25,
            "militiaBase": 4000,
            "militiaRow": 23,
            "supportBase": 200,
            "supportRow": 43,
            "savageBase": 5,
            "savageRow": 69,
            "purifyBase": 200,
            "gradeBonus": 25,
            "parchmentRow": 37,
            "parchmentChance": 0.001,
            "surplusRow": 38,
            "recycleCap": 0.75,
            "marbleBase": 1000,
            "marbleGrowth": 300,
            "mapSpan": 50,
            "early": 100,
            "itemStem": "RGshard",
            "scale": 1,
            "monster": "fm_rat",
            "royalClass": 16,
            "item": "RGenh",
            "chance": 0.001,
            "doubleRow": 39,
            "otherItem": "RGenhB",
            "otherQuantity": 1
        })    
]
}
