import { TesseractRulesModel } from '../model/tesseractRulesModel';

export class TesseractRulesBase { constructor(public index: number, public data: TesseractRulesModel) { } }



export const initTesseractRulesRepo = () => {
    return [    
        new TesseractRulesBase(0, <TesseractRulesModel>{
            "prismaBase": 1000,
            "prismaGrowth": 1.27,
            "prismaMultBase": 2,
            "prismaMultCap": 4,
            "chargeStart": 200,
            "chargeFloor": 50,
            "chargeBonusCap": 100,
            "tenteyecleTalent": 483,
            "cosmosBase": 1.1,
            "mapsWithoutArcaneEnergy": [
                "ForestBOSS",
                "zDesertNightZboss",
                "ySnowCBOSS",
                "xSpaceaaTown",
                "wLavaCBOSS",
                "vSpiritCBOSS",
                "ySnowD3",
                "xSpaceRift"
            ]
        })    
]
}
