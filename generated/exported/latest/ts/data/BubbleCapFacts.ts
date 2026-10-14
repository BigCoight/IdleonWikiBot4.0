import { BubbleCapModel } from '../model/bubbleCapModel';

export class BubbleCapBase { constructor(public index: number, public data: BubbleCapModel) { } }



export const initBubbleCapFacts = () => {
    return [    
        new BubbleCapBase(0, <BubbleCapModel>{
            "key": "AnvilProdCost",
            "most": 90,
            "sharedWith": []
        }),
        new BubbleCapBase(1, <BubbleCapModel>{
            "key": "BubbleCostOr",
            "most": 95,
            "sharedWith": []
        }),
        new BubbleCapBase(2, <BubbleCapModel>{
            "key": "BubbleCostGr",
            "most": 95,
            "sharedWith": []
        }),
        new BubbleCapBase(3, <BubbleCapModel>{
            "key": "BubbleCostPu",
            "most": 95,
            "sharedWith": []
        }),
        new BubbleCapBase(4, <BubbleCapModel>{
            "key": "BubbleCostYe",
            "most": 95,
            "sharedWith": []
        }),
        new BubbleCapBase(5, <BubbleCapModel>{
            "key": "BubbleCost",
            "most": 95,
            "sharedWith": [
                "AlchVials.AlchBubbleCost"
            ]
        }),
        new BubbleCapBase(6, <BubbleCapModel>{
            "key": "StatueStartEXP",
            "most": 50,
            "sharedWith": []
        }),
        new BubbleCapBase(7, <BubbleCapModel>{
            "key": "Y4",
            "most": 35,
            "sharedWith": []
        }),
        new BubbleCapBase(8, <BubbleCapModel>{
            "key": "Y13",
            "most": 20,
            "sharedWith": []
        }),
        new BubbleCapBase(9, <BubbleCapModel>{
            "key": "W14",
            "most": 50,
            "sharedWith": []
        })    
]
}
