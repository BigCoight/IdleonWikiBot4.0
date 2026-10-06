import { AmpDebuffModel } from '../model/ampDebuffModel';

export class AmpDebuffBase { constructor(public index: number, public data: AmpDebuffModel) { } }



export const initAmpDebuffFacts = () => {
    return [    
        new AmpDebuffBase(0, <AmpDebuffModel>{
            "amplifier": 0,
            "formula": "(5000 + 800 * L) * pow(1.25, L)"
        }),
        new AmpDebuffBase(1, <AmpDebuffModel>{
            "amplifier": 1,
            "formula": "(6000 + 4000 * L) * pow(1.3, L)"
        }),
        new AmpDebuffBase(2, <AmpDebuffModel>{
            "amplifier": 2,
            "formula": "5 * L"
        }),
        new AmpDebuffBase(3, <AmpDebuffModel>{
            "amplifier": 3,
            "formula": "(1 + L) * pow(1.05, L)"
        }),
        new AmpDebuffBase(4, <AmpDebuffModel>{
            "amplifier": 4,
            "formula": "(1 + L) * pow(1.07, L)"
        }),
        new AmpDebuffBase(5, <AmpDebuffModel>{
            "amplifier": 5,
            "formula": "1 + L"
        }),
        new AmpDebuffBase(6, <AmpDebuffModel>{
            "amplifier": 6,
            "formula": "4 * L"
        }),
        new AmpDebuffBase(7, <AmpDebuffModel>{
            "amplifier": 7,
            "formula": "L / 10"
        })    
]
}
