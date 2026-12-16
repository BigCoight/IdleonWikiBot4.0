import { GameText } from '../model/gameText';
import { OreMuncherNamedModel } from '../model/oreMuncherNamedModel';

export class OreMuncherNamedBase { constructor(public index: number, public data: OreMuncherNamedModel) { } }



export const initOreMuncherFirstRepo = () => {
    return [    
        new OreMuncherNamedBase(0, <OreMuncherNamedModel>{
            "muncher": 0,
            "name": new GameText("Sparkie")
        })    
]
}
