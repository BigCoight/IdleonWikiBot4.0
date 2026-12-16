import { PetMartDiscountModel } from '../model/petMartDiscountModel';

export class PetMartDiscountBase { constructor(public index: number, public data: PetMartDiscountModel) { } }



export const initPetMartDiscountRepo = () => {
    return [    
        new PetMartDiscountBase(0, <PetMartDiscountModel>{
            "mart": "Pet Mart",
            "discount": 10,
            "times": 33,
            "share": 0.1064516129032258
        }),
        new PetMartDiscountBase(1, <PetMartDiscountModel>{
            "mart": "Pet Mart",
            "discount": 15,
            "times": 4,
            "share": 0.012903225806451613
        }),
        new PetMartDiscountBase(2, <PetMartDiscountModel>{
            "mart": "Pet Mart",
            "discount": 20,
            "times": 14,
            "share": 0.04516129032258064
        }),
        new PetMartDiscountBase(3, <PetMartDiscountModel>{
            "mart": "Pet Mart",
            "discount": 30,
            "times": 5,
            "share": 0.016129032258064516
        }),
        new PetMartDiscountBase(4, <PetMartDiscountModel>{
            "mart": "Pet Mart",
            "discount": 50,
            "times": 2,
            "share": 0.0064516129032258064
        }),
        new PetMartDiscountBase(5, <PetMartDiscountModel>{
            "mart": "Pet Mart+",
            "discount": 10,
            "times": 27,
            "share": 0.08709677419354839
        }),
        new PetMartDiscountBase(6, <PetMartDiscountModel>{
            "mart": "Pet Mart+",
            "discount": 15,
            "times": 12,
            "share": 0.03870967741935484
        }),
        new PetMartDiscountBase(7, <PetMartDiscountModel>{
            "mart": "Pet Mart+",
            "discount": 20,
            "times": 11,
            "share": 0.035483870967741936
        }),
        new PetMartDiscountBase(8, <PetMartDiscountModel>{
            "mart": "Pet Mart+",
            "discount": 30,
            "times": 5,
            "share": 0.016129032258064516
        }),
        new PetMartDiscountBase(9, <PetMartDiscountModel>{
            "mart": "Pet Mart+",
            "discount": 50,
            "times": 5,
            "share": 0.016129032258064516
        })    
]
}
