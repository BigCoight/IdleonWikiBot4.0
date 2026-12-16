import { GameText } from '../model/gameText';
import { OreMuncherNamedModel } from '../model/oreMuncherNamedModel';

export class OreMuncherNamedBase { constructor(public index: number, public data: OreMuncherNamedModel) { } }



export const initOreMuncherRepo = () => {
    return [    
        new OreMuncherNamedBase(0, <OreMuncherNamedModel>{
            "muncher": 0,
            "name": new GameText("Sparkie")
        }),
        new OreMuncherNamedBase(1, <OreMuncherNamedModel>{
            "muncher": 1,
            "name": new GameText("Lunarite")
        }),
        new OreMuncherNamedBase(2, <OreMuncherNamedModel>{
            "muncher": 2,
            "name": new GameText("Vampirium")
        }),
        new OreMuncherNamedBase(3, <OreMuncherNamedModel>{
            "muncher": 3,
            "name": new GameText("Evermere")
        }),
        new OreMuncherNamedBase(4, <OreMuncherNamedModel>{
            "muncher": 4,
            "name": new GameText("Bauble")
        }),
        new OreMuncherNamedBase(5, <OreMuncherNamedModel>{
            "muncher": 5,
            "name": new GameText("Topazium")
        }),
        new OreMuncherNamedBase(6, <OreMuncherNamedModel>{
            "muncher": 6,
            "name": new GameText("Behemoure")
        })    
]
}
