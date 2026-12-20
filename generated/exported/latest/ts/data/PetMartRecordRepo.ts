import { PetMartRecordModel } from '../model/petMartRecordModel';

export class PetMartRecordBase { constructor(public index: number, public data: PetMartRecordModel) { } }



export const initPetMartRecordRepo = () => {
    return [    
        new PetMartRecordBase(0, <PetMartRecordModel>{
            "days": 67,
            "firstDate": "2026-10-13",
            "lastDate": "2026-12-18"
        })    
]
}
