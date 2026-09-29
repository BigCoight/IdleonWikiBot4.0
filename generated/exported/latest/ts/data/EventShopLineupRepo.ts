import { EventShopLineupSlotModel } from '../model/eventShopLineupSlotModel';
import { GameText } from '../model/gameText';

export class EventShopLineupSlotBase { constructor(public index: number, public data: EventShopLineupSlotModel) { } }



export const initEventShopLineupRepo = () => {
    return [    
        new EventShopLineupSlotBase(0, <EventShopLineupSlotModel>{
            "position": 0,
            "upgradeIndex": 10,
            "upgrade": new GameText("Storage_Chest")
        }),
        new EventShopLineupSlotBase(1, <EventShopLineupSlotModel>{
            "position": 1,
            "upgradeIndex": 7,
            "upgrade": new GameText("Gilded_Vote_Button")
        }),
        new EventShopLineupSlotBase(2, <EventShopLineupSlotModel>{
            "position": 2,
            "upgradeIndex": 53,
            "upgrade": new GameText("Dough_Roller")
        }),
        new EventShopLineupSlotBase(3, <EventShopLineupSlotModel>{
            "position": 3,
            "upgradeIndex": 30,
            "upgrade": new GameText("King_of_the_Rack")
        }),
        new EventShopLineupSlotBase(4, <EventShopLineupSlotModel>{
            "position": 4,
            "upgradeIndex": 19,
            "upgrade": new GameText("Smiley_Statue")
        }),
        new EventShopLineupSlotBase(5, <EventShopLineupSlotModel>{
            "position": 5,
            "upgradeIndex": 13,
            "upgrade": new GameText("Ribbon_Connoisseur")
        }),
        new EventShopLineupSlotBase(6, <EventShopLineupSlotModel>{
            "position": 6,
            "upgradeIndex": 55,
            "upgrade": new GameText("Boat_Discount")
        }),
        new EventShopLineupSlotBase(7, <EventShopLineupSlotModel>{
            "position": 7,
            "upgradeIndex": 37,
            "upgrade": new GameText("Rift_Guy_Sticker")
        }),
        new EventShopLineupSlotBase(8, <EventShopLineupSlotModel>{
            "position": 8,
            "upgradeIndex": 51,
            "upgrade": new GameText("Elegant_Ribbons")
        }),
        new EventShopLineupSlotBase(9, <EventShopLineupSlotModel>{
            "position": 9,
            "upgradeIndex": 43,
            "upgrade": new GameText("Magnate_Exotica")
        }),
        new EventShopLineupSlotBase(10, <EventShopLineupSlotModel>{
            "position": 10,
            "upgradeIndex": 54,
            "upgrade": new GameText("Bejeweled_Ladle")
        }),
        new EventShopLineupSlotBase(11, <EventShopLineupSlotModel>{
            "position": 11,
            "upgradeIndex": 52,
            "upgrade": new GameText("Fishmaxxing")
        })    
]
}
