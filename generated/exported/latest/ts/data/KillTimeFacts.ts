import { KillTimeModel } from '../model/killTimeModel';
import { KillTimeSkipModel } from '../model/killTimeSkipModel';

export class KillTimeBase { constructor(public index: number, public data: KillTimeModel) { } }



export const initKillTimeFacts = () => {
    return [    
        new KillTimeBase(0, <KillTimeModel>{
            "skips": [
                {
                    "talent": 362,
                    "chance": 0.5,
                    "afk": "Pets",
                    "seconds": 3
                }
            ],
            "spends": {
                "Pets": [
                    "Territory[i][0]",
                    "OptionsListAccount[87]",
                    "Breeding[round(this._DN2 + 13)][this._DN3]",
                    "Breeding[round(this._DN2 + 22)][this._DN3]"
                ]
            },
            "callers": [
                "ActorEvents_1._event_KILL"
            ]
        })    
]
}
