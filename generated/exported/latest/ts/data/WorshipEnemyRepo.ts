import { WorshipEnemyModel } from '../model/worshipEnemyModel';

export class WorshipEnemyBase { constructor(public index: number, public data: WorshipEnemyModel) { } }



export const initWorshipEnemyRepo = () => {
    return [    
        new WorshipEnemyBase(0, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 0,
            "name": undefined,
            "health": 1
        }),
        new WorshipEnemyBase(1, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 1,
            "name": undefined,
            "health": 3.3
        }),
        new WorshipEnemyBase(2, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 2,
            "name": undefined,
            "health": 12.96
        }),
        new WorshipEnemyBase(3, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 3,
            "name": undefined,
            "health": 59.31899999999999
        }),
        new WorshipEnemyBase(4, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 4,
            "name": undefined,
            "health": 311.16960000000006
        }),
        new WorshipEnemyBase(5, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 5,
            "name": undefined,
            "health": 1845.28125
        }),
        new WorshipEnemyBase(6, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 6,
            "name": undefined,
            "health": 12230.590463999997
        }),
        new WorshipEnemyBase(7, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 7,
            "name": undefined,
            "health": 89741.06778509995
        }),
        new WorshipEnemyBase(8, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 8,
            "name": undefined,
            "health": 723019.6133913604
        }),
        new WorshipEnemyBase(9, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 9,
            "name": undefined,
            "health": 6351461.955384049
        }),
        new WorshipEnemyBase(10, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 10,
            "name": undefined,
            "health": 60466176
        }),
        new WorshipEnemyBase(11, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 11,
            "name": undefined,
            "health": 620506083.8855281
        }),
        new WorshipEnemyBase(12, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 12,
            "name": undefined,
            "health": 6831675453.247421
        }),
        new WorshipEnemyBase(13, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 13,
            "name": undefined,
            "health": 80359676467.1635
        }),
        new WorshipEnemyBase(14, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 14,
            "name": undefined,
            "health": 1006131972417.9158
        }),
        new WorshipEnemyBase(15, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 15,
            "name": undefined,
            "health": 13363461010158.062
        }),
        new WorshipEnemyBase(16, <WorshipEnemyModel>{
            "kind": "rank",
            "number": 16,
            "name": undefined,
            "health": 187721338875244.5
        }),
        new WorshipEnemyBase(17, <WorshipEnemyModel>{
            "kind": "size",
            "number": 1,
            "name": "Zoomo",
            "health": 0.3333333333333333
        }),
        new WorshipEnemyBase(18, <WorshipEnemyModel>{
            "kind": "size",
            "number": 2,
            "name": "Normo",
            "health": 1
        }),
        new WorshipEnemyBase(19, <WorshipEnemyModel>{
            "kind": "size",
            "number": 3,
            "name": "Largo",
            "health": 3
        }),
        new WorshipEnemyBase(20, <WorshipEnemyModel>{
            "kind": "size",
            "number": 4,
            "name": "Gigao",
            "health": 9
        })    
]
}
