import { HatRackRulesModel } from '../model/hatRackRulesModel';

export class HatRackRulesBase { constructor(public index: number, public data: HatRackRulesModel) { } }



export const initHatRackRulesFacts = () => {
    return [    
        new HatRackRulesBase(0, <HatRackRulesModel>{
            "unlockMap": 50,
            "deposited": 46,
            "companion": 31,
            "eventUpgrade": 30,
            "eventTimes": 10,
            "opponent": 21,
            "sushi": 36,
            "per": 100,
            "stats": [
                "Weapon_Power",
                "STR",
                "AGI",
                "WIS",
                "LUK",
                "Defence"
            ],
            "itemType": "Premium Helmet",
            "kind": "aHelmetMTX",
            "uncraftable": 69420,
            "autoSkipped": undefined
        })    
]
}
