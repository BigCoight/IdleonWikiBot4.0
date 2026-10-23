import { EventShopLineupSlotModel } from '../model/eventShopLineupSlotModel';
import { GameText } from '../model/gameText';

export class EventShopLineupSlotBase { constructor(public index: number, public data: EventShopLineupSlotModel) { } }



export const initEventShopLineupRepo = () => {
    return [    
        new EventShopLineupSlotBase(0, <EventShopLineupSlotModel>{
            "position": 0,
            "upgradeIndex": 56,
            "upgrade": new GameText("Big_Clot")
        }),
        new EventShopLineupSlotBase(1, <EventShopLineupSlotModel>{
            "position": 1,
            "upgradeIndex": 59,
            "upgrade": new GameText("Smol_Pouch")
        }),
        new EventShopLineupSlotBase(2, <EventShopLineupSlotModel>{
            "position": 2,
            "upgradeIndex": 62,
            "upgrade": new GameText("Extra_Lumi")
        }),
        new EventShopLineupSlotBase(3, <EventShopLineupSlotModel>{
            "position": 3,
            "upgradeIndex": 64,
            "upgrade": new GameText("Graduate_Thesis")
        }),
        new EventShopLineupSlotBase(4, <EventShopLineupSlotModel>{
            "position": 4,
            "upgradeIndex": 57,
            "upgrade": new GameText("Ivory_Locket")
        }),
        new EventShopLineupSlotBase(5, <EventShopLineupSlotModel>{
            "position": 5,
            "upgradeIndex": 60,
            "upgrade": new GameText("A_North_Star")
        }),
        new EventShopLineupSlotBase(6, <EventShopLineupSlotModel>{
            "position": 6,
            "upgradeIndex": 61,
            "upgrade": new GameText("Organic_Label")
        }),
        new EventShopLineupSlotBase(7, <EventShopLineupSlotModel>{
            "position": 7,
            "upgradeIndex": 65,
            "upgrade": new GameText("Gilded_Awnings")
        }),
        new EventShopLineupSlotBase(8, <EventShopLineupSlotModel>{
            "position": 8,
            "upgradeIndex": 40,
            "upgrade": new GameText("Glimbo_VIP_Pass")
        }),
        new EventShopLineupSlotBase(9, <EventShopLineupSlotModel>{
            "position": 9,
            "upgradeIndex": 63,
            "upgrade": new GameText("Menagerie_Shell")
        }),
        new EventShopLineupSlotBase(10, <EventShopLineupSlotModel>{
            "position": 10,
            "upgradeIndex": 66,
            "upgrade": new GameText("Full_Kitchen_Simmer")
        }),
        new EventShopLineupSlotBase(11, <EventShopLineupSlotModel>{
            "position": 11,
            "upgradeIndex": 67,
            "upgrade": new GameText("Slot_of_Friendship")
        })    
]
}
