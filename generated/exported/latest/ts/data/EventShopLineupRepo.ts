import { EventShopLineupSlotModel } from '../model/eventShopLineupSlotModel';
import { GameText } from '../model/gameText';

export class EventShopLineupSlotBase { constructor(public index: number, public data: EventShopLineupSlotModel) { } }



export const initEventShopLineupRepo = () => {
    return [    
        new EventShopLineupSlotBase(0, <EventShopLineupSlotModel>{
            "position": 0,
            "upgradeIndex": 3,
            "upgrade": new GameText("Equinox_Enhancement")
        }),
        new EventShopLineupSlotBase(1, <EventShopLineupSlotModel>{
            "position": 1,
            "upgradeIndex": 25,
            "upgrade": new GameText("Coolral")
        }),
        new EventShopLineupSlotBase(2, <EventShopLineupSlotModel>{
            "position": 2,
            "upgradeIndex": 41,
            "upgrade": new GameText("Golden_Registrant")
        }),
        new EventShopLineupSlotBase(3, <EventShopLineupSlotModel>{
            "position": 3,
            "upgradeIndex": 68,
            "upgrade": new GameText("Sharp_Pickaxe")
        }),
        new EventShopLineupSlotBase(4, <EventShopLineupSlotModel>{
            "position": 4,
            "upgradeIndex": 38,
            "upgrade": new GameText("Glimbo_Coupon")
        }),
        new EventShopLineupSlotBase(5, <EventShopLineupSlotModel>{
            "position": 5,
            "upgradeIndex": 42,
            "upgrade": new GameText("Glass_Dice")
        }),
        new EventShopLineupSlotBase(6, <EventShopLineupSlotModel>{
            "position": 6,
            "upgradeIndex": 69,
            "upgrade": new GameText("Golden_Vine")
        }),
        new EventShopLineupSlotBase(7, <EventShopLineupSlotModel>{
            "position": 7,
            "upgradeIndex": 70,
            "upgrade": new GameText("Lil_Sack")
        }),
        new EventShopLineupSlotBase(8, <EventShopLineupSlotModel>{
            "position": 8,
            "upgradeIndex": 71,
            "upgrade": new GameText("Omega_Balls")
        }),
        new EventShopLineupSlotBase(9, <EventShopLineupSlotModel>{
            "position": 9,
            "upgradeIndex": 46,
            "upgrade": new GameText("Research_Registrant")
        }),
        new EventShopLineupSlotBase(10, <EventShopLineupSlotModel>{
            "position": 10,
            "upgradeIndex": 47,
            "upgrade": new GameText("Monumental_Reverence")
        }),
        new EventShopLineupSlotBase(11, <EventShopLineupSlotModel>{
            "position": 11,
            "upgradeIndex": 72,
            "upgrade": new GameText("Nametag_Opus")
        })    
]
}
