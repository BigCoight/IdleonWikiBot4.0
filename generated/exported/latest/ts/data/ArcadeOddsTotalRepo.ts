import { ArcadeOddsTotalModel } from '../model/arcadeOddsTotalModel';

export class ArcadeOddsTotalBase { constructor(public index: number, public data: ArcadeOddsTotalModel) { } }



export const initArcadeOddsTotalRepo = () => {
    return [    
        new ArcadeOddsTotalBase(0, <ArcadeOddsTotalModel>{
            "reward": "a7"
        }),
        new ArcadeOddsTotalBase(1, <ArcadeOddsTotalModel>{
            "reward": "a8"
        }),
        new ArcadeOddsTotalBase(2, <ArcadeOddsTotalModel>{
            "reward": "a9"
        }),
        new ArcadeOddsTotalBase(3, <ArcadeOddsTotalModel>{
            "reward": "a10"
        }),
        new ArcadeOddsTotalBase(4, <ArcadeOddsTotalModel>{
            "reward": "a15"
        }),
        new ArcadeOddsTotalBase(5, <ArcadeOddsTotalModel>{
            "reward": "a16"
        }),
        new ArcadeOddsTotalBase(6, <ArcadeOddsTotalModel>{
            "reward": "a11"
        }),
        new ArcadeOddsTotalBase(7, <ArcadeOddsTotalModel>{
            "reward": "a17"
        }),
        new ArcadeOddsTotalBase(8, <ArcadeOddsTotalModel>{
            "reward": "a4"
        }),
        new ArcadeOddsTotalBase(9, <ArcadeOddsTotalModel>{
            "reward": "a5"
        }),
        new ArcadeOddsTotalBase(10, <ArcadeOddsTotalModel>{
            "reward": "a12"
        }),
        new ArcadeOddsTotalBase(11, <ArcadeOddsTotalModel>{
            "reward": "a20"
        }),
        new ArcadeOddsTotalBase(12, <ArcadeOddsTotalModel>{
            "reward": "a19"
        }),
        new ArcadeOddsTotalBase(13, <ArcadeOddsTotalModel>{
            "reward": "a18"
        }),
        new ArcadeOddsTotalBase(14, <ArcadeOddsTotalModel>{
            "reward": "a13"
        }),
        new ArcadeOddsTotalBase(15, <ArcadeOddsTotalModel>{
            "reward": "a21"
        }),
        new ArcadeOddsTotalBase(16, <ArcadeOddsTotalModel>{
            "reward": "a23"
        }),
        new ArcadeOddsTotalBase(17, <ArcadeOddsTotalModel>{
            "reward": "a27"
        }),
        new ArcadeOddsTotalBase(18, <ArcadeOddsTotalModel>{
            "reward": "a14"
        }),
        new ArcadeOddsTotalBase(19, <ArcadeOddsTotalModel>{
            "reward": "a24"
        }),
        new ArcadeOddsTotalBase(20, <ArcadeOddsTotalModel>{
            "reward": "a22"
        }),
        new ArcadeOddsTotalBase(21, <ArcadeOddsTotalModel>{
            "reward": "a25"
        }),
        new ArcadeOddsTotalBase(22, <ArcadeOddsTotalModel>{
            "reward": "a26"
        })    
]
}
