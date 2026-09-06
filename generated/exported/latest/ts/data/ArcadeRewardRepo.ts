import { ArcadeRewardModel } from '../model/arcadeRewardModel';
import { GameText } from '../model/gameText';

export class ArcadeRewardBase { constructor(public index: number, public data: ArcadeRewardModel) { } }



export const initArcadeRewardRepo = () => {
    return [    
        new ArcadeRewardBase(0, <ArcadeRewardModel>{
            "tier": 0,
            "id": new GameText("a0"),
            "amount": "1",
            "chance": 25
        }),
        new ArcadeRewardBase(1, <ArcadeRewardModel>{
            "tier": 0,
            "id": new GameText("a7"),
            "amount": "3",
            "chance": 33.3
        }),
        new ArcadeRewardBase(2, <ArcadeRewardModel>{
            "tier": 0,
            "id": new GameText("a8"),
            "amount": "50xLV",
            "chance": 41.7
        }),
        new ArcadeRewardBase(3, <ArcadeRewardModel>{
            "tier": 1,
            "id": new GameText("a1"),
            "amount": "1",
            "chance": 30
        }),
        new ArcadeRewardBase(4, <ArcadeRewardModel>{
            "tier": 1,
            "id": new GameText("a7"),
            "amount": "6",
            "chance": 40
        }),
        new ArcadeRewardBase(5, <ArcadeRewardModel>{
            "tier": 1,
            "id": new GameText("a9"),
            "amount": "1",
            "chance": 12.2
        }),
        new ArcadeRewardBase(6, <ArcadeRewardModel>{
            "tier": 1,
            "id": new GameText("a10"),
            "amount": "1",
            "chance": 1.4
        }),
        new ArcadeRewardBase(7, <ArcadeRewardModel>{
            "tier": 1,
            "id": new GameText("a15"),
            "amount": "1",
            "chance": 4.4
        }),
        new ArcadeRewardBase(8, <ArcadeRewardModel>{
            "tier": 1,
            "id": new GameText("a16"),
            "amount": "1",
            "chance": 12
        }),
        new ArcadeRewardBase(9, <ArcadeRewardModel>{
            "tier": 2,
            "id": new GameText("a2"),
            "amount": "1",
            "chance": 31
        }),
        new ArcadeRewardBase(10, <ArcadeRewardModel>{
            "tier": 2,
            "id": new GameText("a7"),
            "amount": "12",
            "chance": 20
        }),
        new ArcadeRewardBase(11, <ArcadeRewardModel>{
            "tier": 2,
            "id": new GameText("a9"),
            "amount": "3",
            "chance": 4
        }),
        new ArcadeRewardBase(12, <ArcadeRewardModel>{
            "tier": 2,
            "id": new GameText("a11"),
            "amount": "1",
            "chance": 1
        }),
        new ArcadeRewardBase(13, <ArcadeRewardModel>{
            "tier": 2,
            "id": new GameText("a17"),
            "amount": "1",
            "chance": 4
        }),
        new ArcadeRewardBase(14, <ArcadeRewardModel>{
            "tier": 2,
            "id": new GameText("a16"),
            "amount": "4",
            "chance": 16.5
        }),
        new ArcadeRewardBase(15, <ArcadeRewardModel>{
            "tier": 2,
            "id": new GameText("a4"),
            "amount": "1",
            "chance": 8
        }),
        new ArcadeRewardBase(16, <ArcadeRewardModel>{
            "tier": 2,
            "id": new GameText("a5"),
            "amount": "8",
            "chance": 15.5
        }),
        new ArcadeRewardBase(17, <ArcadeRewardModel>{
            "tier": 3,
            "id": new GameText("a3"),
            "amount": "1",
            "chance": 33
        }),
        new ArcadeRewardBase(18, <ArcadeRewardModel>{
            "tier": 3,
            "id": new GameText("a7"),
            "amount": "75",
            "chance": 18
        }),
        new ArcadeRewardBase(19, <ArcadeRewardModel>{
            "tier": 3,
            "id": new GameText("a12"),
            "amount": "1",
            "chance": 1
        }),
        new ArcadeRewardBase(20, <ArcadeRewardModel>{
            "tier": 3,
            "id": new GameText("a20"),
            "amount": "1",
            "chance": 3.3
        }),
        new ArcadeRewardBase(21, <ArcadeRewardModel>{
            "tier": 3,
            "id": new GameText("a19"),
            "amount": "1",
            "chance": 0.1
        }),
        new ArcadeRewardBase(22, <ArcadeRewardModel>{
            "tier": 3,
            "id": new GameText("a16"),
            "amount": "16",
            "chance": 16.6
        }),
        new ArcadeRewardBase(23, <ArcadeRewardModel>{
            "tier": 3,
            "id": new GameText("a4"),
            "amount": "1",
            "chance": 12
        }),
        new ArcadeRewardBase(24, <ArcadeRewardModel>{
            "tier": 3,
            "id": new GameText("a5"),
            "amount": "20",
            "chance": 16
        }),
        new ArcadeRewardBase(25, <ArcadeRewardModel>{
            "tier": 4,
            "id": new GameText("a7"),
            "amount": "200",
            "chance": 25
        }),
        new ArcadeRewardBase(26, <ArcadeRewardModel>{
            "tier": 4,
            "id": new GameText("a18"),
            "amount": "1",
            "chance": 6
        }),
        new ArcadeRewardBase(27, <ArcadeRewardModel>{
            "tier": 4,
            "id": new GameText("a13"),
            "amount": "1",
            "chance": 2
        }),
        new ArcadeRewardBase(28, <ArcadeRewardModel>{
            "tier": 4,
            "id": new GameText("a21"),
            "amount": "1",
            "chance": 8
        }),
        new ArcadeRewardBase(29, <ArcadeRewardModel>{
            "tier": 4,
            "id": new GameText("a23"),
            "amount": "1",
            "chance": 5
        }),
        new ArcadeRewardBase(30, <ArcadeRewardModel>{
            "tier": 4,
            "id": new GameText("a16"),
            "amount": "50",
            "chance": 18
        }),
        new ArcadeRewardBase(31, <ArcadeRewardModel>{
            "tier": 4,
            "id": new GameText("a4"),
            "amount": "1",
            "chance": 18
        }),
        new ArcadeRewardBase(32, <ArcadeRewardModel>{
            "tier": 4,
            "id": new GameText("a5"),
            "amount": "40",
            "chance": 18
        }),
        new ArcadeRewardBase(33, <ArcadeRewardModel>{
            "tier": 5,
            "id": new GameText("a7"),
            "amount": "500",
            "chance": 20
        }),
        new ArcadeRewardBase(34, <ArcadeRewardModel>{
            "tier": 5,
            "id": new GameText("a14"),
            "amount": "1",
            "chance": 7
        }),
        new ArcadeRewardBase(35, <ArcadeRewardModel>{
            "tier": 5,
            "id": new GameText("a16"),
            "amount": "250",
            "chance": 17
        }),
        new ArcadeRewardBase(36, <ArcadeRewardModel>{
            "tier": 5,
            "id": new GameText("a5"),
            "amount": "100",
            "chance": 35
        }),
        new ArcadeRewardBase(37, <ArcadeRewardModel>{
            "tier": 5,
            "id": new GameText("a24"),
            "amount": "1",
            "chance": 8
        }),
        new ArcadeRewardBase(38, <ArcadeRewardModel>{
            "tier": 5,
            "id": new GameText("a22"),
            "amount": "1",
            "chance": 2
        }),
        new ArcadeRewardBase(39, <ArcadeRewardModel>{
            "tier": 5,
            "id": new GameText("a25"),
            "amount": "3",
            "chance": 8
        }),
        new ArcadeRewardBase(40, <ArcadeRewardModel>{
            "tier": 5,
            "id": new GameText("a26"),
            "amount": "1",
            "chance": 3
        }),
        new ArcadeRewardBase(41, <ArcadeRewardModel>{
            "tier": 6,
            "id": new GameText("a16"),
            "amount": "2000",
            "chance": 100
        }),
        new ArcadeRewardBase(42, <ArcadeRewardModel>{
            "tier": 6,
            "id": new GameText("a7"),
            "amount": "3000",
            "chance": 100
        }),
        new ArcadeRewardBase(43, <ArcadeRewardModel>{
            "tier": 6,
            "id": new GameText("a5"),
            "amount": "250",
            "chance": 100
        })    
]
}
