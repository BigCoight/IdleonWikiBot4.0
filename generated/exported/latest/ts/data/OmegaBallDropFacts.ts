import { OmegaBallDropModel } from '../model/omegaBallDropModel';

export class OmegaBallDropBase { constructor(public index: number, public data: OmegaBallDropModel) { } }



export const initOmegaBallDropFacts = () => {
    return [    
        new OmegaBallDropBase(0, <OmegaBallDropModel>{
            "unlock": 6,
            "found": 626,
            "map": 216
        })    
]
}
