import { OreMuncherNameModel } from '../model/oreMuncherNameModel';

export class OreMuncherNameBase { constructor(public index: number, public data: OreMuncherNameModel) { } }



export const initOreMuncherNameRepo = () => {
    return [    
        new OreMuncherNameBase(0, <OreMuncherNameModel>{
            "muncher": 0,
            "name": "Sparkie"
        }),
        new OreMuncherNameBase(1, <OreMuncherNameModel>{
            "muncher": 1,
            "name": "Lunarite"
        }),
        new OreMuncherNameBase(2, <OreMuncherNameModel>{
            "muncher": 2,
            "name": "Vampirium"
        }),
        new OreMuncherNameBase(3, <OreMuncherNameModel>{
            "muncher": 3,
            "name": "Evermere"
        }),
        new OreMuncherNameBase(4, <OreMuncherNameModel>{
            "muncher": 4,
            "name": "Bauble"
        }),
        new OreMuncherNameBase(5, <OreMuncherNameModel>{
            "muncher": 5,
            "name": "Topazium"
        }),
        new OreMuncherNameBase(6, <OreMuncherNameModel>{
            "muncher": 6,
            "name": "Behemoure"
        })    
]
}
