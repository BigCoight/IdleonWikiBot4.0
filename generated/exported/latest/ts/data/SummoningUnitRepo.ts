import { SummoningUnitModel } from '../model/summoningUnitModel';

export class SummoningUnitBase { constructor(public index: number, public data: SummoningUnitModel) { } }



export const initSummoningUnitRepo = () => {
    return [    
        new SummoningUnitBase(0, <SummoningUnitModel>{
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
        new SummoningUnitBase(1, <SummoningUnitModel>{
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
        new SummoningUnitBase(2, <SummoningUnitModel>{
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
        new SummoningUnitBase(3, <SummoningUnitModel>{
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
        new SummoningUnitBase(4, <SummoningUnitModel>{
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
        new SummoningUnitBase(5, <SummoningUnitModel>{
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
        new SummoningUnitBase(6, <SummoningUnitModel>{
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
        new SummoningUnitBase(7, <SummoningUnitModel>{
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
