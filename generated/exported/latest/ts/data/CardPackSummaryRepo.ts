import { CardPackSummaryModel } from '../model/cardPackSummaryModel';
import { CardPullModel } from '../model/cardPullModel';
import { CardShareModel } from '../model/cardShareModel';
import { SetShareModel } from '../model/setShareModel';

export class CardPackSummaryBase { constructor(public index: number, public data: CardPackSummaryModel) { } }



export const initCardPackSummaryRepo = () => {
    return [    
        new CardPackSummaryBase(0, <CardPackSummaryModel>{
            "pack": "CardPack1",
            "passes": 3,
            "rolls": [
                [
                    0,
                    1,
                    2
                ]
            ],
            "bossByPass": [
                0.050000000000000044,
                0.050000000000000044,
                0.050000000000000044
            ],
            "firstSets": [
                {
                    "category": "Blunder Hills",
                    "chance": 0.5605000000000001
                },
                {
                    "category": "Easy Resources",
                    "chance": 0.38949999999999996
                },
                {
                    "category": "Bosses",
                    "chance": 0.050000000000000044
                }
            ],
            "laterSets": [],
            "firstCard": "CardsA16",
            "firstRequirement": 10,
            "firstPulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "lastBosses": [
                {
                    "item": "CardsZ14",
                    "chance": 0.09
                },
                {
                    "item": "CardsZ0",
                    "chance": 0.3
                },
                {
                    "item": "CardsZ1",
                    "chance": 0.35
                },
                {
                    "item": "CardsZ2",
                    "chance": 0.26
                }
            ]
        }),
        new CardPackSummaryBase(1, <CardPackSummaryModel>{
            "pack": "CardPack2",
            "passes": 4,
            "rolls": [
                [
                    0,
                    1,
                    2,
                    3
                ]
            ],
            "bossByPass": [
                0.13,
                0.13,
                0.13,
                0.13
            ],
            "firstSets": [
                {
                    "category": "Yum-Yum Desert",
                    "chance": 0.35669999999999985
                },
                {
                    "category": "Medium Resources",
                    "chance": 0.5132999999999999
                },
                {
                    "category": "Bosses",
                    "chance": 0.13
                }
            ],
            "laterSets": [],
            "firstCard": "CardsB1",
            "firstRequirement": 10,
            "firstPulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "lastBosses": [
                {
                    "item": "CardsZ15",
                    "chance": 0.04
                },
                {
                    "item": "CardsA15",
                    "chance": 0.05
                },
                {
                    "item": "CardsZ0",
                    "chance": 0.14999999999999997
                },
                {
                    "item": "CardsZ1",
                    "chance": 0.22000000000000003
                },
                {
                    "item": "CardsZ2",
                    "chance": 0.19000000000000003
                },
                {
                    "item": "CardsZ4",
                    "chance": 0.07
                },
                {
                    "item": "CardsZ6",
                    "chance": 0.04666666666666667
                },
                {
                    "item": "CardsZ5",
                    "chance": 0.09333333333333335
                },
                {
                    "item": "CardsZ7",
                    "chance": 0.04666666666666667
                },
                {
                    "item": "CardsZ3",
                    "chance": 0.09333333333333335
                }
            ]
        }),
        new CardPackSummaryBase(2, <CardPackSummaryModel>{
            "pack": "CardPack3",
            "passes": 4,
            "rolls": [
                [
                    0,
                    1,
                    2
                ],
                [
                    3
                ]
            ],
            "bossByPass": [
                0.09999999999999996,
                0.09999999999999996,
                0.09999999999999996,
                1
            ],
            "firstSets": [
                {
                    "category": "Frostbite Tundra",
                    "chance": 0.5489999999999997
                },
                {
                    "category": "Medium Resources",
                    "chance": 0.24803999999999998
                },
                {
                    "category": "Hard Resources",
                    "chance": 0.10296000000000001
                },
                {
                    "category": "Bosses",
                    "chance": 0.09999999999999995
                }
            ],
            "laterSets": [],
            "firstCard": "CardsE0",
            "firstRequirement": 11,
            "firstPulls": [
                {
                    "cards": 12,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 45,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 100,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "lastBosses": [
                {
                    "item": "CardsZ16",
                    "chance": 0.019801980198019802
                },
                {
                    "item": "CardsA15",
                    "chance": 0.019801980198019802
                },
                {
                    "item": "CardsZ0",
                    "chance": 0.019801980198019802
                },
                {
                    "item": "CardsZ1",
                    "chance": 0.0297029702970297
                },
                {
                    "item": "CardsZ2",
                    "chance": 0.04950495049504951
                },
                {
                    "item": "CardsZ3",
                    "chance": 0.039603960396039604
                },
                {
                    "item": "CardsZ4",
                    "chance": 0.08910891089108912
                },
                {
                    "item": "CardsZ5",
                    "chance": 0.17821782178217824
                },
                {
                    "item": "CardsZ6",
                    "chance": 0.18811881188118812
                },
                {
                    "item": "CardsZ12",
                    "chance": 0.06930693069306933
                },
                {
                    "item": "CardsZ7",
                    "chance": 0.1188118811881188
                },
                {
                    "item": "CardsZ8",
                    "chance": 0.10891089108910892
                },
                {
                    "item": "CardsZ9",
                    "chance": 0.06930693069306933
                }
            ]
        }),
        new CardPackSummaryBase(3, <CardPackSummaryModel>{
            "pack": "CardPack4",
            "passes": 3,
            "rolls": [
                [
                    0,
                    1
                ],
                [
                    2
                ]
            ],
            "bossByPass": [
                0,
                0,
                0
            ],
            "firstSets": [
                {
                    "category": "Dungeons",
                    "chance": 1
                }
            ],
            "laterSets": [],
            "firstCard": "CardsX0",
            "firstRequirement": 1.5,
            "firstPulls": [
                {
                    "cards": 1,
                    "share": 0.35000000000000003,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "lastBosses": []
        }),
        new CardPackSummaryBase(4, <CardPackSummaryModel>{
            "pack": "CardPack5",
            "passes": 4,
            "rolls": [
                [
                    0,
                    1,
                    2
                ],
                [
                    3
                ]
            ],
            "bossByPass": [
                0.09999999999999998,
                0.09999999999999998,
                0.09999999999999998,
                1
            ],
            "firstSets": [
                {
                    "category": "Hyperion Nebula",
                    "chance": 0.675
                },
                {
                    "category": "Medium Resources",
                    "chance": 0.14103216
                },
                {
                    "category": "Hard Resources",
                    "chance": 0.06812784000000001
                },
                {
                    "category": "Bosses",
                    "chance": 0.09999999999999998
                }
            ],
            "laterSets": [],
            "firstCard": "CardsG1",
            "firstRequirement": 15,
            "firstPulls": [
                {
                    "cards": 16,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "lastBosses": [
                {
                    "item": "CardsZ12",
                    "chance": 0.1
                },
                {
                    "item": "CardsZ7",
                    "chance": 0.17142857142857143
                },
                {
                    "item": "CardsZ8",
                    "chance": 0.15714285714285714
                },
                {
                    "item": "CardsZ9",
                    "chance": 0.14285714285714285
                },
                {
                    "item": "CardsZ10",
                    "chance": 0.22857142857142856
                },
                {
                    "item": "CardsZ13",
                    "chance": 0.07142857142857142
                },
                {
                    "item": "CardsZ17",
                    "chance": 0.05714285714285714
                },
                {
                    "item": "CardsZ11",
                    "chance": 0.07142857142857142
                }
            ]
        }),
        new CardPackSummaryBase(5, <CardPackSummaryModel>{
            "pack": "CardPack6",
            "passes": 4,
            "rolls": [
                [
                    0,
                    1,
                    2
                ],
                [
                    3
                ]
            ],
            "bossByPass": [
                0.08999999999999997,
                0.08999999999999997,
                0.08999999999999997,
                1
            ],
            "firstSets": [
                {
                    "category": "Smolderin' Plateau",
                    "chance": 0.6279000000000001
                },
                {
                    "category": "Hard Resources",
                    "chance": 0.2821000000000001
                },
                {
                    "category": "Bosses",
                    "chance": 0.08999999999999997
                }
            ],
            "laterSets": [],
            "firstCard": "CardsH1",
            "firstRequirement": 25,
            "firstPulls": [
                {
                    "cards": 26,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 101,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 226,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "lastBosses": [
                {
                    "item": "CardsA15",
                    "chance": 0.0099009900990099
                },
                {
                    "item": "CardsZ15",
                    "chance": 0.04950495049504951
                },
                {
                    "item": "CardsZ9",
                    "chance": 0.04950495049504951
                },
                {
                    "item": "CardsZ16",
                    "chance": 0.04950495049504951
                },
                {
                    "item": "CardsZ10",
                    "chance": 0.0693069306930693
                },
                {
                    "item": "CardsZ13",
                    "chance": 0.0693069306930693
                },
                {
                    "item": "CardsZ17",
                    "chance": 0.09900990099009901
                },
                {
                    "item": "CardsZ11",
                    "chance": 0.12871287128712872
                },
                {
                    "item": "CardsZ18",
                    "chance": 0.22772277227722773
                },
                {
                    "item": "CardsZ19",
                    "chance": 0.1584158415841584
                },
                {
                    "item": "CardsZ20",
                    "chance": 0.0891089108910891
                }
            ]
        }),
        new CardPackSummaryBase(6, <CardPackSummaryModel>{
            "pack": "CardPack7",
            "passes": 4,
            "rolls": [
                [
                    0,
                    1,
                    2
                ],
                [
                    3
                ]
            ],
            "bossByPass": [
                0.08999999999999997,
                0.08999999999999997,
                0.08999999999999997,
                1
            ],
            "firstSets": [
                {
                    "category": "Spirited Valley",
                    "chance": 0.6279
                },
                {
                    "category": "Hard Resources",
                    "chance": 0.2821000000000001
                },
                {
                    "category": "Bosses",
                    "chance": 0.08999999999999997
                }
            ],
            "laterSets": [],
            "firstCard": "CardsI1",
            "firstRequirement": 50,
            "firstPulls": [
                {
                    "cards": 51,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 201,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 451,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "lastBosses": [
                {
                    "item": "CardsA15",
                    "chance": 0.0099009900990099
                },
                {
                    "item": "CardsZ6",
                    "chance": 0.04950495049504951
                },
                {
                    "item": "CardsZ12",
                    "chance": 0.04950495049504951
                },
                {
                    "item": "CardsZ16",
                    "chance": 0.04950495049504951
                },
                {
                    "item": "CardsZ13",
                    "chance": 0.0693069306930693
                },
                {
                    "item": "CardsZ19",
                    "chance": 0.0693069306930693
                },
                {
                    "item": "CardsZ18",
                    "chance": 0.09900990099009901
                },
                {
                    "item": "CardsZ17",
                    "chance": 0.12871287128712872
                },
                {
                    "item": "CardsZ21",
                    "chance": 0.22772277227722773
                },
                {
                    "item": "CardsZ22",
                    "chance": 0.1584158415841584
                },
                {
                    "item": "CardsZ23",
                    "chance": 0.0891089108910891
                }
            ]
        })    
]
}
