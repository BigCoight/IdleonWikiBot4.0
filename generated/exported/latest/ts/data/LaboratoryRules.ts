import { LabRingModel } from '../model/labRingModel';
import { LaboratoryRulesRowModel } from '../model/laboratoryRulesRowModel';

export class LaboratoryRulesRowBase { constructor(public index: number, public data: LaboratoryRulesRowModel) { } }



export const initLaboratoryRules = () => {
    return [    
        new LaboratoryRulesRowBase(0, <LaboratoryRulesRowModel>{
            "node": 8,
            "exempt": [
                19
            ],
            "nodeRanges": {
                "13": 80,
                "8": 80
            },
            "jewelRanges": {
                "9": 80,
                "19": 80,
                "21": 100,
                "22": 100,
                "23": 100
            },
            "baseRange": 80,
            "ring": {
                "jewel": 5,
                "radius": 150,
                "width": 3,
                "colour": "#0099cc"
            },
            "nodeFrame": 38,
            "nodeInset": 6,
            "jewelOffset": 34,
            "backgroundY": 58,
            "prismY": 205,
            "leastBubbles": 3,
            "mostBubbles": 10,
            "firstBubbles": 15,
            "wideBubbles": 30,
            "wideChance": 0.15,
            "bubbleNode": 3,
            "leastLevel": 2,
            "belowLevel": 10000,
            "weekSeconds": 604800,
            "rollScale": 1000,
            "slotSeeds": [
                0,
                500,
                1000
            ],
            "chipOneShort": 10,
            "slotStep": 500,
            "rerollStep": 765,
            "rerollAttempts": 100,
            "alwaysFrom": 21,
            "alwaysTo": 23,
            "blingFrom": 18,
            "blingTo": 20,
            "bling": 37,
            "swapBy": 10,
            "swapLeast": 1
        })    
]
}
