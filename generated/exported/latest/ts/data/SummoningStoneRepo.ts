import { SummoningStoneModel } from '../model/summoningStoneModel';

export class SummoningStoneBase { constructor(public index: number, public data: SummoningStoneModel) { } }



export const initSummoningStoneRepo = () => {
    return [    
        new SummoningStoneBase(0, <SummoningStoneModel>{
            "stone": 0,
            "opponents": [
                86,
                87,
                88,
                89,
                90,
                91,
                92,
                93,
                94
            ],
            "boss": 106,
            "bossDamage": 2000,
            "bossHp": 250000,
            "essenceFont": 628,
            "essenceGlyph": "!"
        }),
        new SummoningStoneBase(1, <SummoningStoneModel>{
            "stone": 1,
            "opponents": [
                0,
                12,
                1,
                9,
                11,
                14,
                15,
                16,
                17,
                18,
                4,
                10,
                8,
                13,
                19
            ],
            "boss": 107,
            "bossDamage": 5000,
            "bossHp": 1000000,
            "essenceFont": 628,
            "essenceGlyph": "@"
        }),
        new SummoningStoneBase(2, <SummoningStoneModel>{
            "stone": 2,
            "opponents": [
                21,
                22,
                23,
                24,
                25,
                26,
                27,
                28,
                29,
                30,
                31
            ],
            "boss": 108,
            "bossDamage": 1000000,
            "bossHp": 150000000,
            "essenceFont": 628,
            "essenceGlyph": "#"
        }),
        new SummoningStoneBase(3, <SummoningStoneModel>{
            "stone": 3,
            "opponents": [
                32,
                33,
                34,
                35,
                36,
                37,
                38,
                39,
                40,
                41,
                42,
                43,
                44,
                45
            ],
            "boss": 109,
            "bossDamage": 75000,
            "bossHp": 10000000,
            "essenceFont": 628,
            "essenceGlyph": "$"
        }),
        new SummoningStoneBase(4, <SummoningStoneModel>{
            "stone": 4,
            "opponents": [
                46,
                47,
                48,
                49,
                50,
                51,
                52,
                53,
                54,
                55,
                56,
                57,
                58
            ],
            "boss": 110,
            "bossDamage": 20000,
            "bossHp": 4000000,
            "essenceFont": 628,
            "essenceGlyph": "&"
        }),
        new SummoningStoneBase(5, <SummoningStoneModel>{
            "stone": 5,
            "opponents": [
                59,
                60,
                61,
                62,
                63,
                64,
                65,
                66,
                67,
                68,
                69,
                70,
                71
            ],
            "boss": 111,
            "bossDamage": 300000,
            "bossHp": 40000000,
            "essenceFont": 628,
            "essenceGlyph": ")"
        }),
        new SummoningStoneBase(6, <SummoningStoneModel>{
            "stone": 6,
            "opponents": [
                72,
                73,
                74,
                75,
                76,
                77,
                78,
                79,
                80,
                81,
                82,
                83,
                84,
                85
            ],
            "boss": 112,
            "bossDamage": 5000000,
            "bossHp": 500000000,
            "essenceFont": 628,
            "essenceGlyph": "{"
        }),
        new SummoningStoneBase(7, <SummoningStoneModel>{
            "stone": 7,
            "opponents": [
                115,
                116,
                117,
                118,
                119,
                120,
                121,
                122,
                123,
                124,
                125,
                126,
                127,
                128,
                129,
                130
            ],
            "boss": 113,
            "bossDamage": 100000000,
            "bossHp": 2000000000,
            "essenceFont": 628,
            "essenceGlyph": "构"
        }),
        new SummoningStoneBase(8, <SummoningStoneModel>{
            "stone": 8,
            "opponents": [],
            "boss": 114,
            "bossDamage": 100000000,
            "bossHp": 12000000000,
            "essenceFont": 628,
            "essenceGlyph": undefined
        })    
]
}
