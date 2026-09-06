import { CarryCapacityBagModel } from '../model/carryCapacityBagModel';
import { GameText } from '../model/gameText';

export class CarryCapacityBagBase { constructor(public index: number, public data: CarryCapacityBagModel) { } }



export const initCarryCapacityRepo = () => {
    return [    
        new CarryCapacityBagBase(0, <CarryCapacityBagModel>{
            "index": 0,
            "carries": [
                new GameText("Ores"),
                new GameText("Bars"),
                new GameText("Barrels")
            ]
        }),
        new CarryCapacityBagBase(1, <CarryCapacityBagModel>{
            "index": 1,
            "carries": [
                new GameText("Logs"),
                new GameText("Leaves")
            ]
        }),
        new CarryCapacityBagBase(2, <CarryCapacityBagModel>{
            "index": 2,
            "carries": [
                new GameText("Health_Food"),
                new GameText("Boost_Food"),
                new GameText("Golden_Food")
            ]
        }),
        new CarryCapacityBagBase(3, <CarryCapacityBagModel>{
            "index": 3,
            "carries": [
                new GameText("Monster_Parts"),
                new GameText("Smithing_Production_Items")
            ]
        }),
        new CarryCapacityBagBase(4, <CarryCapacityBagModel>{
            "index": 4,
            "carries": [
                new GameText("Fish")
            ]
        }),
        new CarryCapacityBagBase(5, <CarryCapacityBagModel>{
            "index": 5,
            "carries": [
                new GameText("Bugs")
            ]
        }),
        new CarryCapacityBagBase(6, <CarryCapacityBagModel>{
            "index": 6,
            "carries": [
                new GameText("Critters"),
                new GameText("Shiny_Critters")
            ]
        }),
        new CarryCapacityBagBase(7, <CarryCapacityBagModel>{
            "index": 7,
            "carries": [
                new GameText("Souls")
            ]
        }),
        new CarryCapacityBagBase(8, <CarryCapacityBagModel>{
            "index": 8,
            "carries": [
                new GameText("Monster_Parts"),
                new GameText("Smithing_Production_Items")
            ]
        })    
]
}
