import { CarryCapacityBagModel } from '../model/carryCapacityBagModel';

export class CarryCapacityBagBase { constructor(public index: number, public data: CarryCapacityBagModel) { } }



export const initCarryCapacityRepo = () => {
    return [    
        new CarryCapacityBagBase(0, <CarryCapacityBagModel>{
            "index": 0,
            "carries": [
                "Ores",
                "Bars",
                "Barrels"
            ]
        }),
        new CarryCapacityBagBase(1, <CarryCapacityBagModel>{
            "index": 1,
            "carries": [
                "Logs",
                "Leaves"
            ]
        }),
        new CarryCapacityBagBase(2, <CarryCapacityBagModel>{
            "index": 2,
            "carries": [
                "Health Food",
                "Boost Food",
                "Golden Food"
            ]
        }),
        new CarryCapacityBagBase(3, <CarryCapacityBagModel>{
            "index": 3,
            "carries": [
                "Monster Parts",
                "Smithing Production Items"
            ]
        }),
        new CarryCapacityBagBase(4, <CarryCapacityBagModel>{
            "index": 4,
            "carries": [
                "Fish"
            ]
        }),
        new CarryCapacityBagBase(5, <CarryCapacityBagModel>{
            "index": 5,
            "carries": [
                "Bugs"
            ]
        }),
        new CarryCapacityBagBase(6, <CarryCapacityBagModel>{
            "index": 6,
            "carries": [
                "Critters",
                "Shiny Critters"
            ]
        }),
        new CarryCapacityBagBase(7, <CarryCapacityBagModel>{
            "index": 7,
            "carries": [
                "Souls"
            ]
        }),
        new CarryCapacityBagBase(8, <CarryCapacityBagModel>{
            "index": 8,
            "carries": [
                "Monster Parts",
                "Smithing Production Items"
            ]
        })    
]
}
