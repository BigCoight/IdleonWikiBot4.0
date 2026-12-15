import { CompanionPoolModel } from '../model/companionPoolModel';

export class CompanionPoolBase { constructor(public index: number, public data: CompanionPoolModel) { } }



export const initCompanionPoolRepo = () => {
    return [    
        new CompanionPoolBase(0, <CompanionPoolModel>{
            "order": 0,
            "name": "Legacy",
            "weighted": true,
            "members": [
                0,
                1,
                2,
                3,
                4,
                5,
                6,
                7,
                8,
                9,
                10
            ],
            "bands": [
                0,
                1,
                3,
                6,
                10
            ]
        }),
        new CompanionPoolBase(1, <CompanionPoolModel>{
            "order": 1,
            "name": "Fallen Spirits",
            "weighted": false,
            "members": [
                12,
                13,
                14,
                15,
                16,
                17,
                18,
                19,
                20,
                21,
                22,
                23
            ],
            "bands": [
                12,
                14,
                17,
                20,
                23
            ]
        }),
        new CompanionPoolBase(2, <CompanionPoolModel>{
            "order": 2,
            "name": "Shallow Waters",
            "weighted": false,
            "members": [
                37,
                38,
                39,
                40,
                41,
                42,
                43,
                44,
                45,
                46,
                47,
                48
            ],
            "bands": [
                37,
                39,
                42,
                45,
                48
            ]
        }),
        new CompanionPoolBase(3, <CompanionPoolModel>{
            "order": 3,
            "name": "Exclusive Pets",
            "weighted": false,
            "members": [
                24,
                25,
                26,
                27,
                28,
                29,
                30,
                31,
                32,
                33,
                34,
                35,
                36,
                49,
                50,
                51,
                52,
                53,
                54,
                55,
                56,
                57,
                105,
                109,
                116,
                126,
                128,
                132,
                143,
                154,
                155,
                156,
                99,
                157,
                111,
                145,
                158,
                159,
                141,
                147,
                148,
                149,
                162,
                87,
                88,
                153,
                163,
                135,
                167,
                168,
                170,
                171,
                172,
                179
            ],
            "bands": []
        }),
        new CompanionPoolBase(4, <CompanionPoolModel>{
            "order": 4,
            "name": "Spectacular Pets",
            "weighted": false,
            "members": [
                11,
                58,
                150,
                151,
                152,
                160,
                161,
                164,
                165,
                166,
                169,
                173,
                174,
                175,
                176,
                177,
                178
            ],
            "bands": []
        })    
]
}
