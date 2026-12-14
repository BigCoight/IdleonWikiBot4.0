import { RandomEventRewardModel } from '../model/randomEventRewardModel';

export class RandomEventRewardBase { constructor(public index: number, public data: RandomEventRewardModel) { } }



export const initRandomEventRewardRepo = () => {
    return [    
        new RandomEventRewardBase(0, <RandomEventRewardModel>{
            "item": "EquipmentHats78",
            "oneIn": 80,
            "event": 0,
            "boss": "Meteor",
            "creditChance": undefined,
            "creditQuantity": undefined,
            "flurboChance": undefined,
            "flurboQuantity": undefined
        }),
        new RandomEventRewardBase(1, <RandomEventRewardModel>{
            "item": "EquipmentRingsChat10",
            "oneIn": 100,
            "event": 0,
            "boss": "Meteor",
            "creditChance": undefined,
            "creditQuantity": undefined,
            "flurboChance": undefined,
            "flurboQuantity": undefined
        }),
        new RandomEventRewardBase(2, <RandomEventRewardModel>{
            "item": "EquipmentToolsHatchet11",
            "oneIn": 120,
            "event": 1,
            "boss": "rocky",
            "creditChance": 0.016,
            "creditQuantity": 1,
            "flurboChance": 0.0025,
            "flurboQuantity": 1
        }),
        new RandomEventRewardBase(3, <RandomEventRewardModel>{
            "item": "EquipmentHats79",
            "oneIn": 60,
            "event": 2,
            "boss": "iceknight",
            "creditChance": 0.2,
            "creditQuantity": 1,
            "flurboChance": 0.08,
            "flurboQuantity": 1
        }),
        new RandomEventRewardBase(4, <RandomEventRewardModel>{
            "item": "ObolKnight",
            "oneIn": 60,
            "event": 2,
            "boss": "iceknight",
            "creditChance": 0.2,
            "creditQuantity": 1,
            "flurboChance": 0.08,
            "flurboQuantity": 1
        }),
        new RandomEventRewardBase(5, <RandomEventRewardModel>{
            "item": "EquipmentTools13",
            "oneIn": 120,
            "event": 3,
            "boss": "snakeZ",
            "creditChance": 0.8,
            "creditQuantity": 1,
            "flurboChance": 0.8,
            "flurboQuantity": 1
        }),
        new RandomEventRewardBase(6, <RandomEventRewardModel>{
            "item": "ObolFrog",
            "oneIn": 60,
            "event": 4,
            "boss": "frogGR",
            "creditChance": 0.8,
            "creditQuantity": 1,
            "flurboChance": 0.8,
            "flurboQuantity": 1
        })    
]
}
