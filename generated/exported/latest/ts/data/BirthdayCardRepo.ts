import { BirthdayCardDropModel } from '../model/birthdayCardDropModel';

export class BirthdayCardDropBase { constructor(public index: number, public data: BirthdayCardDropModel) { } }



export const initBirthdayCardRepo = () => {
    return [    
        new BirthdayCardDropBase(0, <BirthdayCardDropModel>{
            "index": 0,
            "item": "SmithingRecipes1",
            "quantity": undefined,
            "recipe": "EquipmentHats21",
            "chance": 0.013333333333333334
        }),
        new BirthdayCardDropBase(1, <BirthdayCardDropModel>{
            "index": 1,
            "item": "Grasslands1",
            "quantity": 1,
            "recipe": undefined,
            "chance": 0.9866666666666667
        })    
]
}
