import { PetMartRulesRecordModel } from '../model/petMartRulesRecordModel';

export class PetMartRulesRecordBase { constructor(public index: number, public data: PetMartRulesRecordModel) { } }



export const initPetMartRulesRecordFacts = () => {
    return [    
        new PetMartRulesRecordBase(0, <PetMartRulesRecordModel>{
            "badges": [
                90,
                85,
                80,
                70,
                50
            ],
            "slots": 5,
            "leastCompanions": 50
        })    
]
}
