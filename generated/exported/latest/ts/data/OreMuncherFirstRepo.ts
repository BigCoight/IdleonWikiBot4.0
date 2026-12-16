import { GameText } from '../model/gameText';
import { OreMuncherRepoRowModel } from '../model/oreMuncherRepoRowModel';

export class OreMuncherRepoRowBase { constructor(public index: number, public data: OreMuncherRepoRowModel) { } }



export const initOreMuncherFirstRepo = () => {
    return [    
        new OreMuncherRepoRowBase(0, <OreMuncherRepoRowModel>{
            "muncher": 0,
            "name": new GameText("Sparkie")
        })    
]
}
