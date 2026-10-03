import { RandomEventRulesModel } from '../model/randomEventRulesModel';

export class RandomEventRulesBase { constructor(public index: number, public data: RandomEventRulesModel) { } }



export const initRandomEventRulesRepo = () => {
    return [    
        new RandomEventRulesBase(0, <RandomEventRulesModel>{
            "world1Maps": [
                "GrasslandsA",
                "GrasslandsB",
                "SewerA",
                "TreeInteriorA",
                "GrasslandsC",
                "SewerB",
                "JungleA",
                "GrasslandsD",
                "TreeInteriorB",
                "JungleB",
                "JungleC",
                "ForestA",
                "ForestB",
                "ForestC",
                "TreeInteriorC"
            ],
            "world2Maps": [
                "zDesertCalmA",
                "zDesertCalmB",
                "zDesertCalmC",
                "zDesertMildA",
                "zDesertMildB",
                "zDesertMildC",
                "zDesertMildD",
                "zDesertNightA",
                "zDesertNightB",
                "zDesertNightC",
                "zDesertNightD"
            ],
            "world3Maps": [
                "ySnowA1",
                "ySnowA2",
                "ySnowA3",
                "ySnowB1",
                "ySnowB2",
                "ySnowB3",
                "ySnowB4",
                "ySnowB5",
                "ySnowC1",
                "ySnowC2",
                "ySnowC3",
                "ySnowC4",
                "ySnowD1"
            ],
            "world4Maps": [
                "xSpaceA1",
                "xSpaceA2",
                "xSpaceA3",
                "xSpaceA4",
                "xSpaceB1",
                "xSpaceB2",
                "xSpaceB3",
                "xSpaceB4",
                "xSpaceB5",
                "xSpaceC1",
                "xSpaceC2",
                "xSpaceC3",
                "xSpaceC4"
            ],
            "world5Maps": [
                "wLavaA1",
                "wLavaA2",
                "wLavaA3",
                "wLavaA4",
                "wLavaA5",
                "wLavaB1",
                "wLavaB2",
                "wLavaB3",
                "wLavaB4",
                "wLavaB5",
                "wLavaB6",
                "wLavaC1",
                "wLavaC2"
            ],
            "world6Maps": [
                "vSpiritA1",
                "vSpiritA2",
                "vSpiritA3",
                "vSpiritA4",
                "vSpiritA5",
                "vSpiritB1",
                "vSpiritB2",
                "vSpiritB3",
                "vSpiritB4",
                "vSpiritC1",
                "vSpiritC2",
                "vSpiritD1",
                "vSpiritD2",
                "vSpiritD3"
            ]
        })    
]
}
