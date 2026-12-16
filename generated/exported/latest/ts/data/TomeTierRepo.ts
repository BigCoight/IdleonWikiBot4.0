import { TomeTierModel } from '../model/tomeTierModel';

export class TomeTierBase { constructor(public index: number, public data: TomeTierModel) { } }



export const initTomeTierRepo = () => {
    return [    
        new TomeTierBase(0, <TomeTierModel>{
            "tier": 0,
            "name": "50%"
        }),
        new TomeTierBase(1, <TomeTierModel>{
            "tier": 1,
            "name": "25%"
        }),
        new TomeTierBase(2, <TomeTierModel>{
            "tier": 2,
            "name": "10%"
        }),
        new TomeTierBase(3, <TomeTierModel>{
            "tier": 3,
            "name": "5%"
        }),
        new TomeTierBase(4, <TomeTierModel>{
            "tier": 4,
            "name": "1%"
        }),
        new TomeTierBase(5, <TomeTierModel>{
            "tier": 5,
            "name": "0.5%"
        }),
        new TomeTierBase(6, <TomeTierModel>{
            "tier": 6,
            "name": "0.1%"
        }),
        new TomeTierBase(7, <TomeTierModel>{
            "tier": 7,
            "name": "60%"
        }),
        new TomeTierBase(8, <TomeTierModel>{
            "tier": 8,
            "name": "70%"
        }),
        new TomeTierBase(9, <TomeTierModel>{
            "tier": 9,
            "name": "80%"
        }),
        new TomeTierBase(10, <TomeTierModel>{
            "tier": 10,
            "name": "90%"
        }),
        new TomeTierBase(11, <TomeTierModel>{
            "tier": 11,
            "name": "95%"
        }),
        new TomeTierBase(12, <TomeTierModel>{
            "tier": -1,
            "name": undefined
        })    
]
}
