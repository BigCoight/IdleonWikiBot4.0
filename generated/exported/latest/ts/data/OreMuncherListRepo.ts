import { OreMuncherModel } from '../model/oreMuncherModel';

export class OreMuncherBase { constructor(public index: number, public data: OreMuncherModel) { } }



export const initOreMuncherListRepo = () => {
    return [    
        new OreMuncherBase(0, <OreMuncherModel>{
            "muncher": 0
        }),
        new OreMuncherBase(1, <OreMuncherModel>{
            "muncher": 1
        }),
        new OreMuncherBase(2, <OreMuncherModel>{
            "muncher": 2
        }),
        new OreMuncherBase(3, <OreMuncherModel>{
            "muncher": 3
        }),
        new OreMuncherBase(4, <OreMuncherModel>{
            "muncher": 4
        }),
        new OreMuncherBase(5, <OreMuncherModel>{
            "muncher": 5
        }),
        new OreMuncherBase(6, <OreMuncherModel>{
            "muncher": 6
        })    
]
}
