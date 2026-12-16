import { CardRollModel } from '../model/cardRollModel';
import { TrapRollModel } from '../model/trapRollModel';

export class CardRollBase { constructor(public index: number, public data: CardRollModel) { } }



export const initCardRollRepo = () => {
    return [    
        new CardRollBase(0, <CardRollModel>{
            "kind": "Worship",
            "group": "ActorEvents_340._event_4",
            "chance": 0.07,
            "trap": undefined
        }),
        new CardRollBase(1, <CardRollModel>{
            "kind": "Worship",
            "group": "ActorEvents_340._customEvent_TrapStuff",
            "chance": 0.05,
            "trap": undefined
        }),
        new CardRollBase(2, <CardRollModel>{
            "kind": "Worship",
            "group": "ActorEvents_340._customEvent_TrapStuff",
            "chance": 0.05,
            "trap": undefined
        }),
        new CardRollBase(3, <CardRollModel>{
            "kind": "Trapping",
            "group": "ActorEvents_358._event_01sec",
            "chance": undefined,
            "trap": {
                "perHour": 3600,
                "times": 4,
                "power": 0.62,
                "percent": 100
            }
        }),
        new CardRollBase(4, <CardRollModel>{
            "kind": "Trapping",
            "group": "ActorEvents_481._customEvent_anotherThing",
            "chance": undefined,
            "trap": {
                "perHour": 3600,
                "times": 4,
                "power": 0.62,
                "percent": 100
            }
        }),
        new CardRollBase(5, <CardRollModel>{
            "kind": "Trapping",
            "group": "ActorEvents_481._customEvent_anotherThing",
            "chance": undefined,
            "trap": {
                "perHour": 3600,
                "times": 4,
                "power": 0.62,
                "percent": 100
            }
        })    
]
}
