import { JarRupieModel } from '../model/jarRupieModel';

export class JarRupieBase { constructor(public index: number, public data: JarRupieModel) { } }



export const initJarRupieRepo = () => {
    return [    
        new JarRupieBase(0, <JarRupieModel>{
            "rupie": 0,
            "jar": 0,
            "needs": undefined
        }),
        new JarRupieBase(1, <JarRupieModel>{
            "rupie": 1,
            "jar": 0,
            "needs": [
                0,
                100
            ]
        }),
        new JarRupieBase(2, <JarRupieModel>{
            "rupie": 2,
            "jar": 0,
            "needs": [
                1,
                1000
            ]
        }),
        new JarRupieBase(3, <JarRupieModel>{
            "rupie": 3,
            "jar": 3,
            "needs": undefined
        }),
        new JarRupieBase(4, <JarRupieModel>{
            "rupie": 4,
            "jar": 3,
            "needs": [
                3,
                10000
            ]
        }),
        new JarRupieBase(5, <JarRupieModel>{
            "rupie": 5,
            "jar": 3,
            "needs": [
                4,
                500000
            ]
        }),
        new JarRupieBase(6, <JarRupieModel>{
            "rupie": 6,
            "jar": 6,
            "needs": undefined
        }),
        new JarRupieBase(7, <JarRupieModel>{
            "rupie": 7,
            "jar": 6,
            "needs": [
                6,
                6000000
            ]
        }),
        new JarRupieBase(8, <JarRupieModel>{
            "rupie": 8,
            "jar": 6,
            "needs": [
                7,
                50000000
            ]
        }),
        new JarRupieBase(9, <JarRupieModel>{
            "rupie": 10,
            "jar": 5,
            "needs": undefined
        }),
        new JarRupieBase(10, <JarRupieModel>{
            "rupie": 11,
            "jar": 8,
            "needs": undefined
        }),
        new JarRupieBase(11, <JarRupieModel>{
            "rupie": 9,
            "jar": 9,
            "needs": undefined
        })    
]
}
