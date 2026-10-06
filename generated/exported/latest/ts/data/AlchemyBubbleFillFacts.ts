import { AlchemyBubbleFillModel } from '../model/alchemyBubbleFillModel';

export class AlchemyBubbleFillBase { constructor(public index: number, public data: AlchemyBubbleFillModel) { } }



export const initAlchemyBubbleFillFacts = () => {
    return [    
        new AlchemyBubbleFillBase(0, <AlchemyBubbleFillModel>{
            "cauldron": 0,
            "position": 7,
            "text": "Pickaxes and Fishing Rods."
        }),
        new AlchemyBubbleFillBase(1, <AlchemyBubbleFillModel>{
            "cauldron": 1,
            "position": 6,
            "text": "Catching Nets and Traps."
        }),
        new AlchemyBubbleFillBase(2, <AlchemyBubbleFillModel>{
            "cauldron": 2,
            "position": 6,
            "text": "Hatchets and Worship Skulls."
        }),
        new AlchemyBubbleFillBase(3, <AlchemyBubbleFillModel>{
            "cauldron": 0,
            "position": 5,
            "text": undefined
        }),
        new AlchemyBubbleFillBase(4, <AlchemyBubbleFillModel>{
            "cauldron": 1,
            "position": 5,
            "text": undefined
        }),
        new AlchemyBubbleFillBase(5, <AlchemyBubbleFillModel>{
            "cauldron": 2,
            "position": 5,
            "text": undefined
        }),
        new AlchemyBubbleFillBase(6, <AlchemyBubbleFillModel>{
            "cauldron": 3,
            "position": 7,
            "text": undefined
        }),
        new AlchemyBubbleFillBase(7, <AlchemyBubbleFillModel>{
            "cauldron": 3,
            "position": 25,
            "text": undefined
        })    
]
}
