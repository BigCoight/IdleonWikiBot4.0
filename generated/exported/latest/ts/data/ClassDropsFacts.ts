import { ClassDropsModel } from '../model/classDropsModel';
import { ClassRollModel } from '../model/classRollModel';

export class ClassDropsBase { constructor(public index: number, public data: ClassDropsModel) { } }



export const initClassDropsFacts = () => {
    return [    
        new ClassDropsBase(0, <ClassDropsModel>{
            "bones": {
                "chance": 0.25,
                "most": 2,
                "excluded": [
                    "Crystal",
                    "Chest"
                ],
                "excludedMap": undefined,
                "itemPrefix": "Bone",
                "types": {
                    "listed": {
                        "0": [
                            6000,
                            12500,
                            22000,
                            350000
                        ],
                        "1": [
                            400000
                        ]
                    },
                    "ranges": [
                        {
                            "start": 3700,
                            "per": 27,
                            "modulo": 4,
                            "most": 3
                        },
                        {
                            "start": 740,
                            "per": 27,
                            "modulo": 3,
                            "most": 2
                        },
                        {
                            "start": 190,
                            "per": 27,
                            "modulo": 2,
                            "most": 1
                        }
                    ],
                    "otherwise": 0
                },
                "quantities": [
                    {
                        "typeFrom": 3,
                        "least": 0,
                        "after": 3699,
                        "divide": 1,
                        "power": 0.9,
                        "listed": {}
                    },
                    {
                        "typeFrom": 2,
                        "least": 0,
                        "after": 739,
                        "divide": 1,
                        "power": 0.9,
                        "listed": {}
                    },
                    {
                        "typeFrom": 1,
                        "least": 0,
                        "after": 189,
                        "divide": 1,
                        "power": 0.9,
                        "listed": {}
                    },
                    {
                        "typeFrom": 0,
                        "least": 0,
                        "after": 0,
                        "divide": 1,
                        "power": 0.9,
                        "listed": {}
                    }
                ]
            },
            "dust": {
                "chance": 0.25,
                "most": 2,
                "excluded": [
                    "mini",
                    "baba",
                    "Crystal",
                    "Chest"
                ],
                "excludedMap": 216,
                "itemPrefix": "Dust",
                "types": undefined,
                "quantities": []
            },
            "tachyons": {
                "chance": 0.25,
                "most": 2,
                "excluded": [
                    "mini",
                    "baba",
                    "Crystal",
                    "Chest"
                ],
                "excludedMap": 216,
                "itemPrefix": "Tach",
                "types": {
                    "listed": {
                        "0": [
                            8500,
                            17000,
                            175000
                        ],
                        "1": [
                            6000,
                            200000
                        ],
                        "2": [
                            770,
                            870,
                            1500,
                            22000,
                            230000
                        ],
                        "3": [
                            1850,
                            2500
                        ],
                        "4": [
                            12500,
                            400000
                        ],
                        "5": [
                            500000
                        ]
                    },
                    "ranges": [
                        {
                            "start": 10000,
                            "per": 71,
                            "modulo": 6,
                            "most": 5
                        },
                        {
                            "start": 4000,
                            "per": 71,
                            "modulo": 5,
                            "most": 4
                        },
                        {
                            "start": 2750,
                            "per": 35,
                            "modulo": 4,
                            "most": 3
                        },
                        {
                            "start": 800,
                            "per": 35,
                            "modulo": 3,
                            "most": 2
                        },
                        {
                            "start": 250,
                            "per": 35,
                            "modulo": 2,
                            "most": 1
                        }
                    ],
                    "otherwise": 0
                },
                "quantities": [
                    {
                        "typeFrom": 5,
                        "least": 0,
                        "after": 9999,
                        "divide": 8,
                        "power": 0.83,
                        "listed": {}
                    },
                    {
                        "typeFrom": 4,
                        "least": 0,
                        "after": 3999,
                        "divide": 6,
                        "power": 0.87,
                        "listed": {}
                    },
                    {
                        "typeFrom": 3,
                        "least": 5,
                        "after": 2749,
                        "divide": 5,
                        "power": 0.9,
                        "listed": {
                            "1850.0": 40,
                            "2500.0": 80
                        }
                    },
                    {
                        "typeFrom": 2,
                        "least": 3,
                        "after": 799,
                        "divide": 3,
                        "power": 0.9,
                        "listed": {}
                    },
                    {
                        "typeFrom": 1,
                        "least": 0,
                        "after": 249,
                        "divide": 2,
                        "power": 0.9,
                        "listed": {}
                    },
                    {
                        "typeFrom": 0,
                        "least": 0,
                        "after": 0,
                        "divide": 2,
                        "power": 0.9,
                        "listed": {}
                    }
                ]
            },
            "medallionList": 112,
            "medallionItem": "WWcoin",
            "novadustItem": "Dust4"
        })    
]
}
