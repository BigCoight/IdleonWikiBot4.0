import { JellyFreeSlotsModel } from '../model/jellyFreeSlotsModel';

export class JellyFreeSlotsBase { constructor(public index: number, public data: JellyFreeSlotsModel) { } }



export const initJellyFreeSlotRepo = () => {
    return [    
        new JellyFreeSlotsBase(0, <JellyFreeSlotsModel>{
            "source": "start",
            "number": 0,
            "slots": [
                77,
                95,
                78,
                96
            ]
        }),
        new JellyFreeSlotsBase(1, <JellyFreeSlotsModel>{
            "source": "obstruction",
            "number": 1,
            "slots": [
                76,
                94
            ]
        }),
        new JellyFreeSlotsBase(2, <JellyFreeSlotsModel>{
            "source": "obstruction",
            "number": 2,
            "slots": [
                75,
                93
            ]
        })    
]
}
