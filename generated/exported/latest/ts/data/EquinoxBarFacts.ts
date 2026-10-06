import { EquinoxBarStepModel } from '../model/equinoxBarStepModel';

export class EquinoxBarStepBase { constructor(public index: number, public data: EquinoxBarStepModel) { } }



export const initEquinoxBarFacts = () => {
    return [    
        new EquinoxBarStepBase(0, <EquinoxBarStepModel>{
            "upgradeLevels": 1,
            "fillRequired": 163.2
        }),
        new EquinoxBarStepBase(1, <EquinoxBarStepModel>{
            "upgradeLevels": 2,
            "fillRequired": 208.07999999999998
        }),
        new EquinoxBarStepBase(2, <EquinoxBarStepModel>{
            "upgradeLevels": 3,
            "fillRequired": 254.68992000000003
        }),
        new EquinoxBarStepBase(3, <EquinoxBarStepModel>{
            "upgradeLevels": 4,
            "fillRequired": 303.0810048
        }),
        new EquinoxBarStepBase(4, <EquinoxBarStepModel>{
            "upgradeLevels": 5,
            "fillRequired": 353.30585702400003
        }),
        new EquinoxBarStepBase(5, <EquinoxBarStepModel>{
            "upgradeLevels": 6,
            "fillRequired": 405.41847093504003
        }),
        new EquinoxBarStepBase(6, <EquinoxBarStepModel>{
            "upgradeLevels": 7,
            "fillRequired": 459.474267059712
        }),
        new EquinoxBarStepBase(7, <EquinoxBarStepModel>{
            "upgradeLevels": 8,
            "fillRequired": 515.530127640997
        }),
        new EquinoxBarStepBase(8, <EquinoxBarStepModel>{
            "upgradeLevels": 9,
            "fillRequired": 573.6444329387093
        }),
        new EquinoxBarStepBase(9, <EquinoxBarStepModel>{
            "upgradeLevels": 10,
            "fillRequired": 633.8770983972738
        })    
]
}
