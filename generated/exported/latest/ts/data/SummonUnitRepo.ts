import { SummonUnitModel } from '../model/summonUnitModel';

export class SummonUnitBase { constructor(public index: number, public data: SummonUnitModel) { } }



export const initSummonUnitRepo = () => {
    return [    
        new SummonUnitBase(0, <SummonUnitModel>{
            "height": 23,
            "speed": 7,
            "collisionRadius": 17,
            "quantityText": 4,
            "minQuantity": 1,
            "maxQuantity": 8,
            "baseCost": 5,
            "baseHp": 1,
            "baseDamage": 1
        }),
        new SummonUnitBase(1, <SummonUnitModel>{
            "height": 41,
            "speed": 8,
            "collisionRadius": 16,
            "quantityText": 0,
            "minQuantity": 1,
            "maxQuantity": 3,
            "baseCost": 10,
            "baseHp": 1,
            "baseDamage": 3
        }),
        new SummonUnitBase(2, <SummonUnitModel>{
            "height": 38,
            "speed": 1.5,
            "collisionRadius": 22,
            "quantityText": 2,
            "minQuantity": 1,
            "maxQuantity": 2,
            "baseCost": 30,
            "baseHp": 3,
            "baseDamage": 2
        }),
        new SummonUnitBase(3, <SummonUnitModel>{
            "height": 36,
            "speed": 3,
            "collisionRadius": 18,
            "quantityText": 3,
            "minQuantity": 1,
            "maxQuantity": 2,
            "baseCost": 12,
            "baseHp": 1,
            "baseDamage": 0
        }),
        new SummonUnitBase(4, <SummonUnitModel>{
            "height": 36,
            "speed": 11,
            "collisionRadius": 18,
            "quantityText": 1,
            "minQuantity": 1,
            "maxQuantity": 3,
            "baseCost": 8,
            "baseHp": 1,
            "baseDamage": 2
        }),
        new SummonUnitBase(5, <SummonUnitModel>{
            "height": 55,
            "speed": 5,
            "collisionRadius": 28,
            "quantityText": 4,
            "minQuantity": 1,
            "maxQuantity": 3,
            "baseCost": 15,
            "baseHp": 8,
            "baseDamage": 0.75
        }),
        new SummonUnitBase(6, <SummonUnitModel>{
            "height": 40,
            "speed": 5.7,
            "collisionRadius": 21,
            "quantityText": 1,
            "minQuantity": 1,
            "maxQuantity": 5,
            "baseCost": 13,
            "baseHp": 14,
            "baseDamage": 0
        }),
        new SummonUnitBase(7, <SummonUnitModel>{
            "height": 68,
            "speed": 2.8,
            "collisionRadius": 35,
            "quantityText": 3,
            "minQuantity": 1,
            "maxQuantity": 2,
            "baseCost": 150,
            "baseHp": 25,
            "baseDamage": 5
        })    
]
}
