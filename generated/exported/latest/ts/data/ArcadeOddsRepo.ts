import { ArcadeOddsModel } from '../model/arcadeOddsModel';

export class ArcadeOddsBase { constructor(public index: number, public data: ArcadeOddsModel) { } }



export const initArcadeOddsRepo = () => {
    return [    
        new ArcadeOddsBase(0, <ArcadeOddsModel>{
            "reward": "a7",
            "item": undefined,
            "perLaunch": 0.4694025591358014
        }),
        new ArcadeOddsBase(1, <ArcadeOddsModel>{
            "reward": "a8",
            "item": undefined,
            "perLaunch": 0.3657126601809778
        }),
        new ArcadeOddsBase(2, <ArcadeOddsModel>{
            "reward": "a9",
            "item": undefined,
            "perLaunch": 0.05102168155289063
        }),
        new ArcadeOddsBase(3, <ArcadeOddsModel>{
            "reward": "a10",
            "item": "Timecandy1",
            "perLaunch": 0.005485133904187065
        }),
        new ArcadeOddsBase(4, <ArcadeOddsModel>{
            "reward": "a15",
            "item": "Gfoodcoupon",
            "perLaunch": 0.01723899227030221
        }),
        new ArcadeOddsBase(5, <ArcadeOddsModel>{
            "reward": "a16",
            "item": undefined,
            "perLaunch": 0.06429669360111981
        }),
        new ArcadeOddsBase(6, <ArcadeOddsModel>{
            "reward": "a11",
            "item": "Timecandy2",
            "perLaunch": 0.0008056643826722644
        }),
        new ArcadeOddsBase(7, <ArcadeOddsModel>{
            "reward": "a17",
            "item": "ItemsCoupon1",
            "perLaunch": 0.0032226575306890577
        }),
        new ArcadeOddsBase(8, <ArcadeOddsModel>{
            "reward": "a4",
            "item": undefined,
            "perLaunch": 0.009400650306026244
        }),
        new ArcadeOddsBase(9, <ArcadeOddsModel>{
            "reward": "a5",
            "item": undefined,
            "perLaunch": 0.016490473394504292
        }),
        new ArcadeOddsBase(10, <ArcadeOddsModel>{
            "reward": "a12",
            "item": "Timecandy3",
            "perLaunch": 0.0001933697093954517
        }),
        new ArcadeOddsBase(11, <ArcadeOddsModel>{
            "reward": "a20",
            "item": "ExpBalloon2",
            "perLaunch": 0.0006381200410049906
        }),
        new ArcadeOddsBase(12, <ArcadeOddsModel>{
            "reward": "a19",
            "item": "StampC4",
            "perLaunch": 1.5469576751636136e-06
        }),
        new ArcadeOddsBase(13, <ArcadeOddsModel>{
            "reward": "a19",
            "item": "StampC5",
            "perLaunch": 3.558002652876312e-06
        }),
        new ArcadeOddsBase(14, <ArcadeOddsModel>{
            "reward": "a19",
            "item": "StampC8",
            "perLaunch": 1.4232010611505246e-05
        }),
        new ArcadeOddsBase(15, <ArcadeOddsModel>{
            "reward": "a18",
            "item": "ItemsCoupon2",
            "perLaunch": 0.0002116329106342362
        }),
        new ArcadeOddsBase(16, <ArcadeOddsModel>{
            "reward": "a13",
            "item": "Timecandy4",
            "perLaunch": 7.05443035447454e-05
        }),
        new ArcadeOddsBase(17, <ArcadeOddsModel>{
            "reward": "a21",
            "item": "StonePremSTR",
            "perLaunch": 7.054430354474547e-05
        }),
        new ArcadeOddsBase(18, <ArcadeOddsModel>{
            "reward": "a21",
            "item": "StonePremWIS",
            "perLaunch": 7.054430354474547e-05
        }),
        new ArcadeOddsBase(19, <ArcadeOddsModel>{
            "reward": "a21",
            "item": "StonePremAGI",
            "perLaunch": 7.054430354474547e-05
        }),
        new ArcadeOddsBase(20, <ArcadeOddsModel>{
            "reward": "a21",
            "item": "StonePremLUK",
            "perLaunch": 7.054430354474527e-05
        }),
        new ArcadeOddsBase(21, <ArcadeOddsModel>{
            "reward": "a23",
            "item": "GemP9",
            "perLaunch": 0.0001763607588618635
        }),
        new ArcadeOddsBase(22, <ArcadeOddsModel>{
            "reward": "a14",
            "item": "Timecandy6",
            "perLaunch": 5.090534794900701e-05
        }),
        new ArcadeOddsBase(23, <ArcadeOddsModel>{
            "reward": "a24",
            "item": "GemP10",
            "perLaunch": 5.817754051315086e-05
        }),
        new ArcadeOddsBase(24, <ArcadeOddsModel>{
            "reward": "a22",
            "item": "EquipmentHats65",
            "perLaunch": 1.4544385128287715e-05
        }),
        new ArcadeOddsBase(25, <ArcadeOddsModel>{
            "reward": "a25",
            "item": "ExpBalloon3",
            "perLaunch": 5.817754051315086e-05
        }),
        new ArcadeOddsBase(26, <ArcadeOddsModel>{
            "reward": "a26",
            "item": "CardPack2",
            "perLaunch": 1.4544385128287729e-05
        }),
        new ArcadeOddsBase(27, <ArcadeOddsModel>{
            "reward": "a26",
            "item": "CardPack3",
            "perLaunch": 7.2721925641438645e-06
        })    
]
}
