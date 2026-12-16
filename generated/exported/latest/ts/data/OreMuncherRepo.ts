import { GameText } from '../model/gameText';
import { OreMuncherRepoRowModel } from '../model/oreMuncherRepoRowModel';

export class OreMuncherRepoRowBase { constructor(public index: number, public data: OreMuncherRepoRowModel) { } }



export const initOreMuncherRepo = () => {
    return [    
        new OreMuncherRepoRowBase(0, <OreMuncherRepoRowModel>{
            "muncher": 0,
            "name": new GameText("Sparkie")
        }),
        new OreMuncherRepoRowBase(1, <OreMuncherRepoRowModel>{
            "muncher": 1,
            "name": new GameText("Lunarite")
        }),
        new OreMuncherRepoRowBase(2, <OreMuncherRepoRowModel>{
            "muncher": 2,
            "name": new GameText("Vampirium")
        }),
        new OreMuncherRepoRowBase(3, <OreMuncherRepoRowModel>{
            "muncher": 3,
            "name": new GameText("Evermere")
        }),
        new OreMuncherRepoRowBase(4, <OreMuncherRepoRowModel>{
            "muncher": 4,
            "name": new GameText("Bauble")
        }),
        new OreMuncherRepoRowBase(5, <OreMuncherRepoRowModel>{
            "muncher": 5,
            "name": new GameText("Topazium")
        }),
        new OreMuncherRepoRowBase(6, <OreMuncherRepoRowModel>{
            "muncher": 6,
            "name": new GameText("Behemoure")
        })    
]
}
