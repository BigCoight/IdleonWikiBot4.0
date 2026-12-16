import { PetMartScreenModel } from '../model/petMartScreenModel';

export class PetMartScreenBase { constructor(public index: number, public data: PetMartScreenModel) { } }



export const initPetMartScreenRepo = () => {
    return [    
        new PetMartScreenBase(0, <PetMartScreenModel>{
            "day": 299,
            "date": "2026-12-13",
            "badges": [
                10,
                15,
                20,
                30,
                50
            ],
            "slots": 5,
            "leastCompanions": 50
        })    
]
}
