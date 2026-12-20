import { PetMartDiscountModel } from '../model/petMartDiscountModel';

export class PetMartDiscountBase { constructor(public index: number, public data: PetMartDiscountModel) { } }



export const initPetMartDiscountRepo = () => {
    return [    
        new PetMartDiscountBase(0, <PetMartDiscountModel>{
            "mart": "Pet Mart",
            "discount": 10,
            "times": 34,
            "share": 0.10149253731343283
        }),
        new PetMartDiscountBase(1, <PetMartDiscountModel>{
            "mart": "Pet Mart",
            "discount": 15,
            "times": 4,
            "share": 0.011940298507462687
        }),
        new PetMartDiscountBase(2, <PetMartDiscountModel>{
            "mart": "Pet Mart",
            "discount": 20,
            "times": 16,
            "share": 0.04776119402985075
        }),
        new PetMartDiscountBase(3, <PetMartDiscountModel>{
            "mart": "Pet Mart",
            "discount": 30,
            "times": 5,
            "share": 0.014925373134328358
        }),
        new PetMartDiscountBase(4, <PetMartDiscountModel>{
            "mart": "Pet Mart",
            "discount": 50,
            "times": 2,
            "share": 0.005970149253731343
        }),
        new PetMartDiscountBase(5, <PetMartDiscountModel>{
            "mart": "Pet Mart+",
            "discount": 10,
            "times": 31,
            "share": 0.09253731343283582
        }),
        new PetMartDiscountBase(6, <PetMartDiscountModel>{
            "mart": "Pet Mart+",
            "discount": 15,
            "times": 14,
            "share": 0.041791044776119404
        }),
        new PetMartDiscountBase(7, <PetMartDiscountModel>{
            "mart": "Pet Mart+",
            "discount": 20,
            "times": 14,
            "share": 0.041791044776119404
        }),
        new PetMartDiscountBase(8, <PetMartDiscountModel>{
            "mart": "Pet Mart+",
            "discount": 30,
            "times": 6,
            "share": 0.01791044776119403
        }),
        new PetMartDiscountBase(9, <PetMartDiscountModel>{
            "mart": "Pet Mart+",
            "discount": 50,
            "times": 5,
            "share": 0.014925373134328358
        })    
]
}
