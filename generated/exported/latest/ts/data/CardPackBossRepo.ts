import { BossCardSharesModel } from '../model/bossCardSharesModel';
import { PackShareModel } from '../model/packShareModel';

export class BossCardSharesBase { constructor(public index: number, public data: BossCardSharesModel) { } }



export const initCardPackBossRepo = () => {
    return [    
        new BossCardSharesBase(0, <BossCardSharesModel>{
            "item": "CardsZ14",
            "shares": [
                {
                    "chance": 0.09
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(1, <BossCardSharesModel>{
            "item": "CardsZ0",
            "shares": [
                {
                    "chance": 0.3
                },
                {
                    "chance": 0.14999999999999997
                },
                {
                    "chance": 0.019801980198019802
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(2, <BossCardSharesModel>{
            "item": "CardsZ1",
            "shares": [
                {
                    "chance": 0.35
                },
                {
                    "chance": 0.22000000000000003
                },
                {
                    "chance": 0.0297029702970297
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(3, <BossCardSharesModel>{
            "item": "CardsZ2",
            "shares": [
                {
                    "chance": 0.26
                },
                {
                    "chance": 0.19000000000000003
                },
                {
                    "chance": 0.04950495049504951
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(4, <BossCardSharesModel>{
            "item": "CardsZ15",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": 0.04
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.04950495049504951
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(5, <BossCardSharesModel>{
            "item": "CardsA15",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": 0.05
                },
                {
                    "chance": 0.019801980198019802
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.0099009900990099
                },
                {
                    "chance": 0.0099009900990099
                }
            ]
        }),
        new BossCardSharesBase(6, <BossCardSharesModel>{
            "item": "CardsZ4",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": 0.07
                },
                {
                    "chance": 0.08910891089108912
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(7, <BossCardSharesModel>{
            "item": "CardsZ6",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": 0.04666666666666667
                },
                {
                    "chance": 0.18811881188118812
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.04950495049504951
                }
            ]
        }),
        new BossCardSharesBase(8, <BossCardSharesModel>{
            "item": "CardsZ5",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": 0.09333333333333335
                },
                {
                    "chance": 0.17821782178217824
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(9, <BossCardSharesModel>{
            "item": "CardsZ7",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": 0.04666666666666667
                },
                {
                    "chance": 0.1188118811881188
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.17142857142857143
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(10, <BossCardSharesModel>{
            "item": "CardsZ3",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": 0.09333333333333335
                },
                {
                    "chance": 0.039603960396039604
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(11, <BossCardSharesModel>{
            "item": "CardsZ16",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.019801980198019802
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.04950495049504951
                },
                {
                    "chance": 0.04950495049504951
                }
            ]
        }),
        new BossCardSharesBase(12, <BossCardSharesModel>{
            "item": "CardsZ12",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.06930693069306933
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.1
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.04950495049504951
                }
            ]
        }),
        new BossCardSharesBase(13, <BossCardSharesModel>{
            "item": "CardsZ8",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.10891089108910892
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.15714285714285714
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(14, <BossCardSharesModel>{
            "item": "CardsZ9",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.06930693069306933
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.14285714285714285
                },
                {
                    "chance": 0.04950495049504951
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(15, <BossCardSharesModel>{
            "item": "CardsZ10",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.22857142857142856
                },
                {
                    "chance": 0.0693069306930693
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(16, <BossCardSharesModel>{
            "item": "CardsZ13",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.07142857142857142
                },
                {
                    "chance": 0.0693069306930693
                },
                {
                    "chance": 0.0693069306930693
                }
            ]
        }),
        new BossCardSharesBase(17, <BossCardSharesModel>{
            "item": "CardsZ17",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.05714285714285714
                },
                {
                    "chance": 0.09900990099009901
                },
                {
                    "chance": 0.12871287128712872
                }
            ]
        }),
        new BossCardSharesBase(18, <BossCardSharesModel>{
            "item": "CardsZ11",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.07142857142857142
                },
                {
                    "chance": 0.12871287128712872
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(19, <BossCardSharesModel>{
            "item": "CardsZ18",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.22772277227722773
                },
                {
                    "chance": 0.09900990099009901
                }
            ]
        }),
        new BossCardSharesBase(20, <BossCardSharesModel>{
            "item": "CardsZ19",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.1584158415841584
                },
                {
                    "chance": 0.0693069306930693
                }
            ]
        }),
        new BossCardSharesBase(21, <BossCardSharesModel>{
            "item": "CardsZ20",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.0891089108910891
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new BossCardSharesBase(22, <BossCardSharesModel>{
            "item": "CardsZ21",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.22772277227722773
                }
            ]
        }),
        new BossCardSharesBase(23, <BossCardSharesModel>{
            "item": "CardsZ22",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.1584158415841584
                }
            ]
        }),
        new BossCardSharesBase(24, <BossCardSharesModel>{
            "item": "CardsZ23",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.0891089108910891
                }
            ]
        })    
]
}
