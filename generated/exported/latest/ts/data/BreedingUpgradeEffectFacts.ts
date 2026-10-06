import { BreedingUpgradeEffectModel } from '../model/breedingUpgradeEffectModel';

export class BreedingUpgradeEffectBase { constructor(public index: number, public data: BreedingUpgradeEffectModel) { } }



export const initBreedingUpgradeEffectFacts = () => {
    return [    
        new BreedingUpgradeEffectBase(0, <BreedingUpgradeEffectModel>{
            "index": 0,
            "kind": "linear",
            "scale": 1,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 1,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(1, <BreedingUpgradeEffectModel>{
            "index": 1,
            "kind": "linear",
            "scale": 4,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 1,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(2, <BreedingUpgradeEffectModel>{
            "index": 2,
            "kind": "linear",
            "scale": 1,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 5,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(3, <BreedingUpgradeEffectModel>{
            "index": 3,
            "kind": "linear",
            "scale": 25,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 10,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(4, <BreedingUpgradeEffectModel>{
            "index": 4,
            "kind": "linear",
            "scale": 1,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 15,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(5, <BreedingUpgradeEffectModel>{
            "index": 5,
            "kind": "one_plus",
            "scale": 0.25,
            "power": undefined,
            "achievement": 221,
            "step": 0.1,
            "most": 2,
            "unlockLevel": 20,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(6, <BreedingUpgradeEffectModel>{
            "index": 6,
            "kind": "linear",
            "scale": 6,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 25,
            "mineheadMax": true
        }),
        new BreedingUpgradeEffectBase(7, <BreedingUpgradeEffectModel>{
            "index": 7,
            "kind": "one_plus",
            "scale": 0.15,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 30,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(8, <BreedingUpgradeEffectModel>{
            "index": 8,
            "kind": "one_plus",
            "scale": 2,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 40,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(9, <BreedingUpgradeEffectModel>{
            "index": 9,
            "kind": "one_plus",
            "scale": 0.02,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 50,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(10, <BreedingUpgradeEffectModel>{
            "index": 10,
            "kind": "linear",
            "scale": 10,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 60,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(11, <BreedingUpgradeEffectModel>{
            "index": 11,
            "kind": "power",
            "scale": 12,
            "power": 0.698,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 70,
            "mineheadMax": false
        }),
        new BreedingUpgradeEffectBase(12, <BreedingUpgradeEffectModel>{
            "index": 12,
            "kind": "linear",
            "scale": 5,
            "power": undefined,
            "achievement": undefined,
            "step": undefined,
            "most": undefined,
            "unlockLevel": 80,
            "mineheadMax": false
        })    
]
}
