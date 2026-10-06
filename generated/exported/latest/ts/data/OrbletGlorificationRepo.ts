import { GameText } from '../model/gameText';
import { OrbletGlorificationModel } from '../model/orbletGlorificationModel';

export class OrbletGlorificationBase { constructor(public index: number, public data: OrbletGlorificationModel) { } }



export const initOrbletGlorificationRepo = () => {
    return [    
        new OrbletGlorificationBase(0, <OrbletGlorificationModel>{
            "position": 4,
            "name": "GLORIFICATION",
            "levelSet": 1,
            "setBeforePaying": true,
            "price": 32,
            "shownPrice": 25,
            "chance": 0.1,
            "offer": new GameText("10%_chance_to_Glorify_the_current_Outpost"),
            "glorified": new GameText("This_outpost_is_Glorified!_It_gets_+10_PTS,_2x_Rank_EXP,_and_+1_Worker."),
            "noOutpost": new GameText("This_map_has_no_outpost.")
        })    
]
}
