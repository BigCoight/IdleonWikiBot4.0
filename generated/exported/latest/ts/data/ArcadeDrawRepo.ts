import { ArcadeDrawModel } from '../model/arcadeDrawModel';

export class ArcadeDrawBase { constructor(public index: number, public data: ArcadeDrawModel) { } }



export const initArcadeDrawRepo = () => {
    return [    
        new ArcadeDrawBase(0, <ArcadeDrawModel>{
            "tier": 0,
            "reward": "a0",
            "chance": 0.25
        }),
        new ArcadeDrawBase(1, <ArcadeDrawModel>{
            "tier": 0,
            "reward": "a7",
            "chance": 0.333
        }),
        new ArcadeDrawBase(2, <ArcadeDrawModel>{
            "tier": 0,
            "reward": "a8",
            "chance": 0.417
        }),
        new ArcadeDrawBase(3, <ArcadeDrawModel>{
            "tier": 1,
            "reward": "a1",
            "chance": 0.3
        }),
        new ArcadeDrawBase(4, <ArcadeDrawModel>{
            "tier": 1,
            "reward": "a7",
            "chance": 0.4
        }),
        new ArcadeDrawBase(5, <ArcadeDrawModel>{
            "tier": 1,
            "reward": "a9",
            "chance": 0.122
        }),
        new ArcadeDrawBase(6, <ArcadeDrawModel>{
            "tier": 1,
            "reward": "a10",
            "chance": 0.014
        }),
        new ArcadeDrawBase(7, <ArcadeDrawModel>{
            "tier": 1,
            "reward": "a15",
            "chance": 0.044
        }),
        new ArcadeDrawBase(8, <ArcadeDrawModel>{
            "tier": 1,
            "reward": "a16",
            "chance": 0.12
        }),
        new ArcadeDrawBase(9, <ArcadeDrawModel>{
            "tier": 2,
            "reward": "a2",
            "chance": 0.31
        }),
        new ArcadeDrawBase(10, <ArcadeDrawModel>{
            "tier": 2,
            "reward": "a7",
            "chance": 0.2
        }),
        new ArcadeDrawBase(11, <ArcadeDrawModel>{
            "tier": 2,
            "reward": "a9",
            "chance": 0.04
        }),
        new ArcadeDrawBase(12, <ArcadeDrawModel>{
            "tier": 2,
            "reward": "a11",
            "chance": 0.01
        }),
        new ArcadeDrawBase(13, <ArcadeDrawModel>{
            "tier": 2,
            "reward": "a17",
            "chance": 0.04
        }),
        new ArcadeDrawBase(14, <ArcadeDrawModel>{
            "tier": 2,
            "reward": "a16",
            "chance": 0.165
        }),
        new ArcadeDrawBase(15, <ArcadeDrawModel>{
            "tier": 2,
            "reward": "a4",
            "chance": 0.08
        }),
        new ArcadeDrawBase(16, <ArcadeDrawModel>{
            "tier": 2,
            "reward": "a5",
            "chance": 0.155
        }),
        new ArcadeDrawBase(17, <ArcadeDrawModel>{
            "tier": 3,
            "reward": "a3",
            "chance": 0.33
        }),
        new ArcadeDrawBase(18, <ArcadeDrawModel>{
            "tier": 3,
            "reward": "a7",
            "chance": 0.18
        }),
        new ArcadeDrawBase(19, <ArcadeDrawModel>{
            "tier": 3,
            "reward": "a12",
            "chance": 0.01
        }),
        new ArcadeDrawBase(20, <ArcadeDrawModel>{
            "tier": 3,
            "reward": "a20",
            "chance": 0.033
        }),
        new ArcadeDrawBase(21, <ArcadeDrawModel>{
            "tier": 3,
            "reward": "a19",
            "chance": 0.0009
        }),
        new ArcadeDrawBase(22, <ArcadeDrawModel>{
            "tier": 3,
            "reward": "a16",
            "chance": 0.1661
        }),
        new ArcadeDrawBase(23, <ArcadeDrawModel>{
            "tier": 3,
            "reward": "a4",
            "chance": 0.12
        }),
        new ArcadeDrawBase(24, <ArcadeDrawModel>{
            "tier": 3,
            "reward": "a5",
            "chance": 0.16
        }),
        new ArcadeDrawBase(25, <ArcadeDrawModel>{
            "tier": 4,
            "reward": "a7",
            "chance": 0.25
        }),
        new ArcadeDrawBase(26, <ArcadeDrawModel>{
            "tier": 4,
            "reward": "a18",
            "chance": 0.06
        }),
        new ArcadeDrawBase(27, <ArcadeDrawModel>{
            "tier": 4,
            "reward": "a13",
            "chance": 0.02
        }),
        new ArcadeDrawBase(28, <ArcadeDrawModel>{
            "tier": 4,
            "reward": "a21",
            "chance": 0.08
        }),
        new ArcadeDrawBase(29, <ArcadeDrawModel>{
            "tier": 4,
            "reward": "a23",
            "chance": 0.05
        }),
        new ArcadeDrawBase(30, <ArcadeDrawModel>{
            "tier": 4,
            "reward": "a16",
            "chance": 0.18
        }),
        new ArcadeDrawBase(31, <ArcadeDrawModel>{
            "tier": 4,
            "reward": "a27",
            "chance": 0.01
        }),
        new ArcadeDrawBase(32, <ArcadeDrawModel>{
            "tier": 4,
            "reward": "a4",
            "chance": 0.17
        }),
        new ArcadeDrawBase(33, <ArcadeDrawModel>{
            "tier": 4,
            "reward": "a5",
            "chance": 0.18
        }),
        new ArcadeDrawBase(34, <ArcadeDrawModel>{
            "tier": 5,
            "reward": "a7",
            "chance": 0.2
        }),
        new ArcadeDrawBase(35, <ArcadeDrawModel>{
            "tier": 5,
            "reward": "a14",
            "chance": 0.07
        }),
        new ArcadeDrawBase(36, <ArcadeDrawModel>{
            "tier": 5,
            "reward": "a16",
            "chance": 0.17
        }),
        new ArcadeDrawBase(37, <ArcadeDrawModel>{
            "tier": 5,
            "reward": "a5",
            "chance": 0.35
        }),
        new ArcadeDrawBase(38, <ArcadeDrawModel>{
            "tier": 5,
            "reward": "a24",
            "chance": 0.08
        }),
        new ArcadeDrawBase(39, <ArcadeDrawModel>{
            "tier": 5,
            "reward": "a22",
            "chance": 0.02
        }),
        new ArcadeDrawBase(40, <ArcadeDrawModel>{
            "tier": 5,
            "reward": "a25",
            "chance": 0.08
        }),
        new ArcadeDrawBase(41, <ArcadeDrawModel>{
            "tier": 5,
            "reward": "a26",
            "chance": 0.03
        }),
        new ArcadeDrawBase(42, <ArcadeDrawModel>{
            "tier": 6,
            "reward": "a16",
            "chance": 1
        }),
        new ArcadeDrawBase(43, <ArcadeDrawModel>{
            "tier": 6,
            "reward": "a7",
            "chance": 1
        }),
        new ArcadeDrawBase(44, <ArcadeDrawModel>{
            "tier": 6,
            "reward": "a5",
            "chance": 1
        })    
]
}
