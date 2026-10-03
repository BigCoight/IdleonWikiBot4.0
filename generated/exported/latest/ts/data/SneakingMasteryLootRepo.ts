import { GameText } from '../model/gameText';
import { SneakingMasteryLootModel } from '../model/sneakingMasteryLootModel';

export class SneakingMasteryLootBase { constructor(public index: number, public data: SneakingMasteryLootModel) { } }



export const initSneakingMasteryLootRepo = () => {
    return [    
        new SneakingMasteryLootBase(0, <SneakingMasteryLootModel>{
            "rank": 1,
            "floor": 1,
            "item": "NjGem0",
            "itemName": new GameText("Aquamarine"),
            "chance": 0.08,
            "classType": undefined,
            "className": undefined
        }),
        new SneakingMasteryLootBase(1, <SneakingMasteryLootModel>{
            "rank": 1,
            "floor": 3,
            "item": "NjGem1",
            "itemName": new GameText("Malachite"),
            "chance": 0.07,
            "classType": undefined,
            "className": undefined
        }),
        new SneakingMasteryLootBase(2, <SneakingMasteryLootModel>{
            "rank": 1,
            "floor": 5,
            "item": "NjGem2",
            "itemName": new GameText("Garnet"),
            "chance": 0.06,
            "classType": undefined,
            "className": undefined
        }),
        new SneakingMasteryLootBase(3, <SneakingMasteryLootModel>{
            "rank": 1,
            "floor": 8,
            "item": "NjGem3",
            "itemName": new GameText("Starite"),
            "chance": 0.05,
            "classType": undefined,
            "className": undefined
        }),
        new SneakingMasteryLootBase(4, <SneakingMasteryLootModel>{
            "rank": 1,
            "floor": 4,
            "item": "NjGem6",
            "itemName": new GameText("Emerald"),
            "chance": 0.08,
            "classType": 29,
            "className": new GameText("WIND_WALKER")
        }),
        new SneakingMasteryLootBase(5, <SneakingMasteryLootModel>{
            "rank": 1,
            "floor": 9,
            "item": "NjGem7",
            "itemName": new GameText("Firefrost"),
            "chance": 0.08,
            "classType": 29,
            "className": new GameText("WIND_WALKER")
        }),
        new SneakingMasteryLootBase(6, <SneakingMasteryLootModel>{
            "rank": 2,
            "floor": 2,
            "item": "NjTr20",
            "itemName": new GameText("Gold_Beads"),
            "chance": 0.15,
            "classType": undefined,
            "className": undefined
        }),
        new SneakingMasteryLootBase(7, <SneakingMasteryLootModel>{
            "rank": 2,
            "floor": 2,
            "item": "NjGem4",
            "itemName": new GameText("Topaz"),
            "chance": 0.05,
            "classType": undefined,
            "className": undefined
        }),
        new SneakingMasteryLootBase(8, <SneakingMasteryLootModel>{
            "rank": 2,
            "floor": 3,
            "item": "NjTr24",
            "itemName": new GameText("Gold_Q_Mark"),
            "chance": 0.14,
            "classType": undefined,
            "className": undefined
        }),
        new SneakingMasteryLootBase(9, <SneakingMasteryLootModel>{
            "rank": 2,
            "floor": 4,
            "item": "NjTr21",
            "itemName": new GameText("Gold_Star"),
            "chance": 0.14,
            "classType": undefined,
            "className": undefined
        }),
        new SneakingMasteryLootBase(10, <SneakingMasteryLootModel>{
            "rank": 2,
            "floor": 6,
            "item": "NjTr22",
            "itemName": new GameText("Gold_Sai"),
            "chance": 0.13,
            "classType": undefined,
            "className": undefined
        }),
        new SneakingMasteryLootBase(11, <SneakingMasteryLootModel>{
            "rank": 2,
            "floor": 6,
            "item": "NjGem5",
            "itemName": new GameText("Moissanite"),
            "chance": 0.05,
            "classType": undefined,
            "className": undefined
        }),
        new SneakingMasteryLootBase(12, <SneakingMasteryLootModel>{
            "rank": 2,
            "floor": 9,
            "item": "NjTr23",
            "itemName": new GameText("Gold_Envelope"),
            "chance": 0.12,
            "classType": undefined,
            "className": undefined
        })    
]
}
