import { EventShopEditionModel } from '../model/eventShopEditionModel';
import { EventShopHistoryModel } from '../model/eventShopHistoryModel';
import { GameText } from '../model/gameText';

export class EventShopHistoryBase { constructor(public index: number, public data: EventShopHistoryModel) { } }



export const initEventShopHistoryRepo = () => {
    return [    
        new EventShopHistoryBase(0, <EventShopHistoryModel>{
            "index": 0,
            "name": new GameText("Golden_Tome"),
            "editions": [
                {
                    "build": "0.2.12b",
                    "event": "SumOn",
                    "eventName": undefined,
                    "edition": "Summer Break 2024",
                    "name": new GameText("Golden_Tome"),
                    "price": 25,
                    "position": 0
                },
                {
                    "build": "0.2.34b",
                    "event": "BabaBooeyOn",
                    "eventName": undefined,
                    "edition": "Anniversary 2025",
                    "name": new GameText("Golden_Tome"),
                    "price": 25,
                    "position": 3
                },
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Golden_Tome"),
                    "price": 25,
                    "position": 0
                },
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Golden_Tome"),
                    "price": 35,
                    "position": 0
                }
            ]
        }),
        new EventShopHistoryBase(1, <EventShopHistoryModel>{
            "index": 1,
            "name": new GameText("Stamp_Stack"),
            "editions": [
                {
                    "build": "0.2.12b",
                    "event": "SumOn",
                    "eventName": undefined,
                    "edition": "Summer Break 2024",
                    "name": new GameText("Stamp_Stack"),
                    "price": 20,
                    "position": 1
                },
                {
                    "build": "0.2.28",
                    "event": "ValOn",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2025",
                    "name": new GameText("Stamp_Stack"),
                    "price": 30,
                    "position": 3
                },
                {
                    "build": "0.2.38",
                    "event": "SummerFRlessgo",
                    "eventName": undefined,
                    "edition": "Summer Break 2025",
                    "name": new GameText("Stamp_Stack"),
                    "price": 30,
                    "position": 1
                },
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Stamp_Stack"),
                    "price": 30,
                    "position": 1
                }
            ]
        }),
        new EventShopHistoryBase(2, <EventShopHistoryModel>{
            "index": 2,
            "name": new GameText("Bubble_Broth"),
            "editions": [
                {
                    "build": "0.2.12b",
                    "event": "SumOn",
                    "eventName": undefined,
                    "edition": "Summer Break 2024",
                    "name": new GameText("Bubble_Broth"),
                    "price": 15,
                    "position": 2
                },
                {
                    "build": "0.2.38",
                    "event": "SummerFRlessgo",
                    "eventName": undefined,
                    "edition": "Summer Break 2025",
                    "name": new GameText("Bubble_Broth"),
                    "price": 20,
                    "position": 5
                },
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Bubble_Broth"),
                    "price": 20,
                    "position": 0
                }
            ]
        }),
        new EventShopHistoryBase(3, <EventShopHistoryModel>{
            "index": 3,
            "name": new GameText("Equinox_Enhancement"),
            "editions": [
                {
                    "build": "0.2.12b",
                    "event": "SumOn",
                    "eventName": undefined,
                    "edition": "Summer Break 2024",
                    "name": new GameText("Equinox_Enhancement"),
                    "price": 15,
                    "position": 3
                },
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Equinox_Enhancement"),
                    "price": 15,
                    "position": 0
                },
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Equinox_Enhancement"),
                    "price": 15,
                    "position": 0
                }
            ]
        }),
        new EventShopHistoryBase(4, <EventShopHistoryModel>{
            "index": 4,
            "name": new GameText("Supreme_Wiring"),
            "editions": [
                {
                    "build": "0.2.24",
                    "event": "WintoOn",
                    "eventName": undefined,
                    "edition": "Giftmas 2024",
                    "name": new GameText("Supreme_Wiring"),
                    "price": 45,
                    "position": 0
                },
                {
                    "build": "1.00e",
                    "event": "WeeklyDealz",
                    "eventName": undefined,
                    "edition": "Cropfall 2025",
                    "name": new GameText("Supreme_Wiring"),
                    "price": 45,
                    "position": 5
                },
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Supreme_Wiring"),
                    "price": 45,
                    "position": 4
                }
            ]
        }),
        new EventShopHistoryBase(5, <EventShopHistoryModel>{
            "index": 5,
            "name": new GameText("Sleepy_Joe_Armstrong"),
            "editions": [
                {
                    "build": "0.2.24",
                    "event": "WintoOn",
                    "eventName": undefined,
                    "edition": "Giftmas 2024",
                    "name": new GameText("Sleepy_Joe_Armstrong"),
                    "price": 25,
                    "position": 1
                },
                {
                    "build": "1.00e",
                    "event": "WeeklyDealz",
                    "eventName": undefined,
                    "edition": "Cropfall 2025",
                    "name": new GameText("Sleepy_Joe_Armstrong"),
                    "price": 25,
                    "position": 1
                }
            ]
        }),
        new EventShopHistoryBase(6, <EventShopHistoryModel>{
            "index": 6,
            "name": new GameText("Village_Encouragement"),
            "editions": [
                {
                    "build": "0.2.24",
                    "event": "WintoOn",
                    "eventName": undefined,
                    "edition": "Giftmas 2024",
                    "name": new GameText("Village_Encouragement"),
                    "price": 30,
                    "position": 2
                },
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Village_Encouragement"),
                    "price": 40,
                    "position": 2
                }
            ]
        }),
        new EventShopHistoryBase(7, <EventShopHistoryModel>{
            "index": 7,
            "name": new GameText("Gilded_Vote_Button"),
            "editions": [
                {
                    "build": "0.2.24",
                    "event": "WintoOn",
                    "eventName": undefined,
                    "edition": "Giftmas 2024",
                    "name": new GameText("Gilded_Vote_Button"),
                    "price": 35,
                    "position": 3
                },
                {
                    "build": "0.2.34b",
                    "event": "BabaBooeyOn",
                    "eventName": undefined,
                    "edition": "Anniversary 2025",
                    "name": new GameText("Gilded_Vote_Button"),
                    "price": 35,
                    "position": 2
                },
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Gilded_Vote_Button"),
                    "price": 35,
                    "position": 3
                },
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Gilded_Vote_Button"),
                    "price": 35,
                    "position": 1
                }
            ]
        }),
        new EventShopHistoryBase(8, <EventShopHistoryModel>{
            "index": 8,
            "name": new GameText("Extra_Page"),
            "editions": [
                {
                    "build": "0.2.28",
                    "event": "ValOn",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2025",
                    "name": new GameText("Extra_Page"),
                    "price": 20,
                    "position": 0
                },
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Extra_Page"),
                    "price": 20,
                    "position": 1
                }
            ]
        }),
        new EventShopHistoryBase(9, <EventShopHistoryModel>{
            "index": 9,
            "name": new GameText("Coin_Stacking"),
            "editions": [
                {
                    "build": "0.2.28",
                    "event": "ValOn",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2025",
                    "name": new GameText("Coin_Stacking"),
                    "price": 15,
                    "position": 1
                },
                {
                    "build": "1.00e",
                    "event": "WeeklyDealz",
                    "eventName": undefined,
                    "edition": "Cropfall 2025",
                    "name": new GameText("Coin_Stacking"),
                    "price": 15,
                    "position": 2
                },
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Coin_Stacking"),
                    "price": 15,
                    "position": 0
                }
            ]
        }),
        new EventShopHistoryBase(10, <EventShopHistoryModel>{
            "index": 10,
            "name": new GameText("Storage_Chest"),
            "editions": [
                {
                    "build": "0.2.28",
                    "event": "ValOn",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2025",
                    "name": new GameText("More_Storage"),
                    "price": 10,
                    "position": 2
                },
                {
                    "build": "0.2.38",
                    "event": "SummerFRlessgo",
                    "eventName": undefined,
                    "edition": "Summer Break 2025",
                    "name": new GameText("Storage_Chest"),
                    "price": 15,
                    "position": 2
                },
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Storage_Chest"),
                    "price": 15,
                    "position": 3
                },
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Storage_Chest"),
                    "price": 20,
                    "position": 0
                }
            ]
        }),
        new EventShopHistoryBase(11, <EventShopHistoryModel>{
            "index": 11,
            "name": new GameText("Storage_Vault"),
            "editions": [
                {
                    "build": "0.2.34b",
                    "event": "BabaBooeyOn",
                    "eventName": undefined,
                    "edition": "Anniversary 2025",
                    "name": new GameText("Storage_Vault"),
                    "price": 32,
                    "position": 0
                },
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Storage_Vault"),
                    "price": 40,
                    "position": 4
                }
            ]
        }),
        new EventShopHistoryBase(12, <EventShopHistoryModel>{
            "index": 12,
            "name": new GameText("Secret_Pouch"),
            "editions": [
                {
                    "build": "0.2.34b",
                    "event": "BabaBooeyOn",
                    "eventName": undefined,
                    "edition": "Anniversary 2025",
                    "name": new GameText("Secret_Pouch"),
                    "price": 27,
                    "position": 4
                },
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Secret_Pouch"),
                    "price": 27,
                    "position": 2
                },
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Secret_Pouch"),
                    "price": 30,
                    "position": 3
                }
            ]
        }),
        new EventShopHistoryBase(13, <EventShopHistoryModel>{
            "index": 13,
            "name": new GameText("Ribbon_Connoisseur"),
            "editions": [
                {
                    "build": "0.2.34b",
                    "event": "BabaBooeyOn",
                    "eventName": undefined,
                    "edition": "Anniversary 2025",
                    "name": new GameText("Ribbon_Connoisseur"),
                    "price": 35,
                    "position": 1
                },
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Ribbon_Connoisseur"),
                    "price": 55,
                    "position": 5
                },
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Ribbon_Connoisseur"),
                    "price": 60,
                    "position": 5
                }
            ]
        }),
        new EventShopHistoryBase(14, <EventShopHistoryModel>{
            "index": 14,
            "name": new GameText("Golden_Square"),
            "editions": [
                {
                    "build": "0.2.34b",
                    "event": "BabaBooeyOn",
                    "eventName": undefined,
                    "edition": "Anniversary 2025",
                    "name": new GameText("Golden_Square"),
                    "price": 23,
                    "position": 7
                },
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Golden_Square"),
                    "price": 23,
                    "position": 1
                }
            ]
        }),
        new EventShopHistoryBase(15, <EventShopHistoryModel>{
            "index": 15,
            "name": new GameText("Summoning_Star"),
            "editions": [
                {
                    "build": "0.2.34b",
                    "event": "BabaBooeyOn",
                    "eventName": undefined,
                    "edition": "Anniversary 2025",
                    "name": new GameText("Summoning_Star"),
                    "price": 30,
                    "position": 5
                },
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Summoning_Star"),
                    "price": 30,
                    "position": 4
                },
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Summoning_Star"),
                    "price": 50,
                    "position": 4
                }
            ]
        }),
        new EventShopHistoryBase(16, <EventShopHistoryModel>{
            "index": 16,
            "name": new GameText("Royal_Vote_Button"),
            "editions": [
                {
                    "build": "0.2.34b",
                    "event": "BabaBooeyOn",
                    "eventName": undefined,
                    "edition": "Anniversary 2025",
                    "name": new GameText("Royal_Vote_Button"),
                    "price": 25,
                    "position": 6
                },
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Royal_Vote_Button"),
                    "price": 25,
                    "position": 5
                }
            ]
        }),
        new EventShopHistoryBase(17, <EventShopHistoryModel>{
            "index": 17,
            "name": new GameText("Another_Page"),
            "editions": [
                {
                    "build": "0.2.38",
                    "event": "SummerFRlessgo",
                    "eventName": undefined,
                    "edition": "Summer Break 2025",
                    "name": new GameText("Extra_Page"),
                    "price": 22,
                    "position": 7
                },
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Another_Page"),
                    "price": 50,
                    "position": 5
                }
            ]
        }),
        new EventShopHistoryBase(18, <EventShopHistoryModel>{
            "index": 18,
            "name": new GameText("Extra_Exaltedness"),
            "editions": [
                {
                    "build": "0.2.38",
                    "event": "SummerFRlessgo",
                    "eventName": undefined,
                    "edition": "Summer Break 2025",
                    "name": new GameText("Extra_Exaltedness"),
                    "price": 35,
                    "position": 4
                },
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Extra_Exaltedness"),
                    "price": 35,
                    "position": 6
                }
            ]
        }),
        new EventShopHistoryBase(19, <EventShopHistoryModel>{
            "index": 19,
            "name": new GameText("Smiley_Statue"),
            "editions": [
                {
                    "build": "0.2.38",
                    "event": "SummerFRlessgo",
                    "eventName": undefined,
                    "edition": "Summer Break 2025",
                    "name": new GameText("Smiley_Statue"),
                    "price": 30,
                    "position": 3
                },
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Smiley_Statue"),
                    "price": 70,
                    "position": 6
                },
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Smiley_Statue"),
                    "price": 90,
                    "position": 4
                }
            ]
        }),
        new EventShopHistoryBase(20, <EventShopHistoryModel>{
            "index": 20,
            "name": new GameText("Government_Subsidy"),
            "editions": [
                {
                    "build": "0.2.38",
                    "event": "SummerFRlessgo",
                    "eventName": undefined,
                    "edition": "Summer Break 2025",
                    "name": new GameText("Government_Subsidy"),
                    "price": 17,
                    "position": 6
                },
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Government_Subsidy"),
                    "price": 17,
                    "position": 2
                }
            ]
        }),
        new EventShopHistoryBase(21, <EventShopHistoryModel>{
            "index": 21,
            "name": new GameText("Automated_Mail"),
            "editions": [
                {
                    "build": "0.2.38",
                    "event": "SummerFRlessgo",
                    "eventName": undefined,
                    "edition": "Summer Break 2025",
                    "name": new GameText("Automated_Mail"),
                    "price": 15,
                    "position": 0
                },
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Automated_Mail"),
                    "price": 15,
                    "position": 2
                }
            ]
        }),
        new EventShopHistoryBase(22, <EventShopHistoryModel>{
            "index": 22,
            "name": new GameText("Friendly_Slot"),
            "editions": [
                {
                    "build": "1.00e",
                    "event": "WeeklyDealz",
                    "eventName": undefined,
                    "edition": "Cropfall 2025",
                    "name": new GameText("Friendly_Slot"),
                    "price": 12,
                    "position": 3
                },
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Friendly_Slot"),
                    "price": 12,
                    "position": 1
                }
            ]
        }),
        new EventShopHistoryBase(23, <EventShopHistoryModel>{
            "index": 23,
            "name": new GameText("Fossil_Meritocracy"),
            "editions": [
                {
                    "build": "1.00e",
                    "event": "WeeklyDealz",
                    "eventName": undefined,
                    "edition": "Cropfall 2025",
                    "name": new GameText("Fossil_Meritocracy"),
                    "price": 45,
                    "position": 4
                },
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Fossil_Meritocracy"),
                    "price": 45,
                    "position": 5
                }
            ]
        }),
        new EventShopHistoryBase(24, <EventShopHistoryModel>{
            "index": 24,
            "name": new GameText("Bonus_Points"),
            "editions": [
                {
                    "build": "1.00e",
                    "event": "WeeklyDealz",
                    "eventName": undefined,
                    "edition": "Cropfall 2025",
                    "name": new GameText("Bonus_Points"),
                    "price": 20,
                    "position": 0
                },
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Bonus_Points"),
                    "price": 20,
                    "position": 2
                }
            ]
        }),
        new EventShopHistoryBase(25, <EventShopHistoryModel>{
            "index": 25,
            "name": new GameText("Coolral"),
            "editions": [
                {
                    "build": "1.00e",
                    "event": "WeeklyDealz",
                    "eventName": undefined,
                    "edition": "Cropfall 2025",
                    "name": new GameText("Coolral"),
                    "price": 30,
                    "position": 6
                },
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Coolral"),
                    "price": 30,
                    "position": 1
                }
            ]
        }),
        new EventShopHistoryBase(26, <EventShopHistoryModel>{
            "index": 26,
            "name": new GameText("Plain_Showcase"),
            "editions": [
                {
                    "build": "1.00e",
                    "event": "WeeklyDealz",
                    "eventName": undefined,
                    "edition": "Cropfall 2025",
                    "name": new GameText("Plain_Showcase"),
                    "price": 35,
                    "position": 7
                },
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Plain_Showcase"),
                    "price": 35,
                    "position": 6
                }
            ]
        }),
        new EventShopHistoryBase(27, <EventShopHistoryModel>{
            "index": 27,
            "name": new GameText("Singed_Tome"),
            "editions": [
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Singed_Tome"),
                    "price": 125,
                    "position": 8
                },
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Singed_Tome"),
                    "price": 125,
                    "position": 8
                }
            ]
        }),
        new EventShopHistoryBase(28, <EventShopHistoryModel>{
            "index": 28,
            "name": new GameText("Higgs_Boson"),
            "editions": [
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Higgs_Boson"),
                    "price": 150,
                    "position": 9
                },
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Higgs_Boson"),
                    "price": 150,
                    "position": 11
                },
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Higgs_Boson"),
                    "price": 150,
                    "position": 8
                }
            ]
        }),
        new EventShopHistoryBase(29, <EventShopHistoryModel>{
            "index": 29,
            "name": new GameText("Worldclass_Showcase"),
            "editions": [
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Worldclass_Showcase"),
                    "price": 180,
                    "position": 10
                },
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Worldclass_Showcase"),
                    "price": 180,
                    "position": 9
                }
            ]
        }),
        new EventShopHistoryBase(30, <EventShopHistoryModel>{
            "index": 30,
            "name": new GameText("King_of_the_Rack"),
            "editions": [
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("King_of_the_Rack"),
                    "price": 30,
                    "position": 6
                },
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("King_of_the_Rack"),
                    "price": 35,
                    "position": 3
                }
            ]
        }),
        new EventShopHistoryBase(31, <EventShopHistoryModel>{
            "index": 31,
            "name": new GameText("Omega_Bubble"),
            "editions": [
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Omega_Bubble"),
                    "price": 75,
                    "position": 11
                },
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Omega_Bubble"),
                    "price": 75,
                    "position": 10
                },
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Omega_Bubble"),
                    "price": 90,
                    "position": 9
                }
            ]
        }),
        new EventShopHistoryBase(32, <EventShopHistoryModel>{
            "index": 32,
            "name": new GameText("Legend_Scroll"),
            "editions": [
                {
                    "build": "1.04",
                    "event": "SummerSummer",
                    "eventName": undefined,
                    "edition": "Giftmas 2025",
                    "name": new GameText("Plain_Showcase"),
                    "price": 25,
                    "position": 7
                }
            ]
        }),
        new EventShopHistoryBase(33, <EventShopHistoryModel>{
            "index": 33,
            "name": new GameText("Kaleidoscope"),
            "editions": [
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Kaleidoscope"),
                    "price": 35,
                    "position": 5
                }
            ]
        }),
        new EventShopHistoryBase(34, <EventShopHistoryModel>{
            "index": 34,
            "name": new GameText("Magnifying_Glass"),
            "editions": [
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Magnifying_Glass"),
                    "price": 25,
                    "position": 1
                }
            ]
        }),
        new EventShopHistoryBase(35, <EventShopHistoryModel>{
            "index": 35,
            "name": new GameText("Keen_Observations"),
            "editions": [
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Keen_Observations"),
                    "price": 33,
                    "position": 4
                }
            ]
        }),
        new EventShopHistoryBase(36, <EventShopHistoryModel>{
            "index": 36,
            "name": new GameText("Shape_Obsession"),
            "editions": [
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Shape_Obsession"),
                    "price": 200,
                    "position": 9
                },
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Shape_Obsession"),
                    "price": 200,
                    "position": 8
                }
            ]
        }),
        new EventShopHistoryBase(37, <EventShopHistoryModel>{
            "index": 37,
            "name": new GameText("Rift_Guy_Sticker"),
            "editions": [
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Rift_Guy_Sticker"),
                    "price": 75,
                    "position": 6
                },
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Rift_Guy_Sticker"),
                    "price": 75,
                    "position": 7
                }
            ]
        }),
        new EventShopHistoryBase(38, <EventShopHistoryModel>{
            "index": 38,
            "name": new GameText("Glimbo_Coupon"),
            "editions": [
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Glimbo_Coupon"),
                    "price": 60,
                    "position": 7
                },
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Glimbo_Coupon"),
                    "price": 60,
                    "position": 4
                }
            ]
        }),
        new EventShopHistoryBase(39, <EventShopHistoryModel>{
            "index": 39,
            "name": new GameText("Tiny_Cog_Twins"),
            "editions": [
                {
                    "build": "1.06",
                    "event": "LovelyDovey",
                    "eventName": undefined,
                    "edition": "Valenslimes Day 2026",
                    "name": new GameText("Tiny_Cog_Twins"),
                    "price": 175,
                    "position": 8
                },
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Tiny_Cog_Twins"),
                    "price": 175,
                    "position": 9
                }
            ]
        }),
        new EventShopHistoryBase(40, <EventShopHistoryModel>{
            "index": 40,
            "name": new GameText("Glimbo_VIP_Pass"),
            "editions": [
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Glimbo_VIP_Pass"),
                    "price": 199,
                    "position": 10
                },
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Glimbo_VIP_Pass"),
                    "price": 210,
                    "position": 8
                }
            ]
        }),
        new EventShopHistoryBase(41, <EventShopHistoryModel>{
            "index": 41,
            "name": new GameText("Golden_Registrant"),
            "editions": [
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Golden_Registrant"),
                    "price": 15,
                    "position": 3
                },
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Golden_Registrant"),
                    "price": 15,
                    "position": 2
                }
            ]
        }),
        new EventShopHistoryBase(42, <EventShopHistoryModel>{
            "index": 42,
            "name": new GameText("Glass_Dice"),
            "editions": [
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Glass_Dice"),
                    "price": 35,
                    "position": 7
                },
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Glass_Dice"),
                    "price": 35,
                    "position": 5
                }
            ]
        }),
        new EventShopHistoryBase(43, <EventShopHistoryModel>{
            "index": 43,
            "name": new GameText("Magnate_Exotica"),
            "editions": [
                {
                    "build": "1.09",
                    "event": "NowayyyYes",
                    "eventName": new GameText("Pots_o_Gold"),
                    "edition": "Goldrush 2026",
                    "name": new GameText("Magnate_Exotica"),
                    "price": 170,
                    "position": 11
                },
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Magnate_Exotica"),
                    "price": 170,
                    "position": 9
                }
            ]
        }),
        new EventShopHistoryBase(44, <EventShopHistoryModel>{
            "index": 44,
            "name": new GameText("Minehead_Money"),
            "editions": [
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Minehead_Money"),
                    "price": 35,
                    "position": 7
                }
            ]
        }),
        new EventShopHistoryBase(45, <EventShopHistoryModel>{
            "index": 45,
            "name": new GameText("Sushi_Stackz"),
            "editions": [
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Sushi_Stackz"),
                    "price": 20,
                    "position": 3
                }
            ]
        }),
        new EventShopHistoryBase(46, <EventShopHistoryModel>{
            "index": 46,
            "name": new GameText("Research_Registrant"),
            "editions": [
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Research_Registrant"),
                    "price": 150,
                    "position": 10
                },
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Research_Registrant"),
                    "price": 180,
                    "position": 9
                }
            ]
        }),
        new EventShopHistoryBase(47, <EventShopHistoryModel>{
            "index": 47,
            "name": new GameText("Monumental_Reverence"),
            "editions": [
                {
                    "build": "1.13",
                    "event": "EventioG",
                    "eventName": new GameText("Birthday_Ticket"),
                    "edition": "Anniversary 2026",
                    "name": new GameText("Monumental_Reverence"),
                    "price": 100,
                    "position": 11
                },
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Monumental_Reverence"),
                    "price": 175,
                    "position": 10
                }
            ]
        }),
        new EventShopHistoryBase(48, <EventShopHistoryModel>{
            "index": 48,
            "name": new GameText("Noble_Sluggo"),
            "editions": [
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Noble_Sluggo"),
                    "price": 90,
                    "position": 7
                }
            ]
        }),
        new EventShopHistoryBase(49, <EventShopHistoryModel>{
            "index": 49,
            "name": new GameText("Doggie_Sticker"),
            "editions": [
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("Doggie_Sticker"),
                    "price": 250,
                    "position": 10
                }
            ]
        }),
        new EventShopHistoryBase(50, <EventShopHistoryModel>{
            "index": 50,
            "name": new GameText("6_Star_Cardifiers"),
            "editions": [
                {
                    "build": "1.19",
                    "event": "SummerFunner",
                    "eventName": new GameText("Buried_Treasure"),
                    "edition": "Summer Break 2026",
                    "name": new GameText("6_Star_Cardifiers"),
                    "price": 200,
                    "position": 11
                }
            ]
        }),
        new EventShopHistoryBase(51, <EventShopHistoryModel>{
            "index": 51,
            "name": new GameText("Elegant_Ribbons"),
            "editions": [
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Elegant_Ribbons"),
                    "price": 190,
                    "position": 8
                }
            ]
        }),
        new EventShopHistoryBase(52, <EventShopHistoryModel>{
            "index": 52,
            "name": new GameText("Fishmaxxing"),
            "editions": [
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Fishmaxxing"),
                    "price": 275,
                    "position": 11
                }
            ]
        }),
        new EventShopHistoryBase(53, <EventShopHistoryModel>{
            "index": 53,
            "name": new GameText("Dough_Roller"),
            "editions": [
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Dough_Roller"),
                    "price": 50,
                    "position": 2
                }
            ]
        }),
        new EventShopHistoryBase(54, <EventShopHistoryModel>{
            "index": 54,
            "name": new GameText("Bejeweled_Ladle"),
            "editions": [
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Bejeweled_Ladle"),
                    "price": 250,
                    "position": 10
                }
            ]
        }),
        new EventShopHistoryBase(55, <EventShopHistoryModel>{
            "index": 55,
            "name": new GameText("Boat_Discount"),
            "editions": [
                {
                    "build": "1.20c",
                    "event": "CropFun",
                    "eventName": new GameText("Singed_Cards"),
                    "edition": "Cropfall 2026",
                    "name": new GameText("Boat_Discount"),
                    "price": 100,
                    "position": 6
                }
            ]
        }),
        new EventShopHistoryBase(56, <EventShopHistoryModel>{
            "index": 56,
            "name": new GameText("Big_Clot"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Big_Clot"),
                    "price": 30,
                    "position": 0
                }
            ]
        }),
        new EventShopHistoryBase(57, <EventShopHistoryModel>{
            "index": 57,
            "name": new GameText("Ivory_Locket"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Ivory_Locket"),
                    "price": 100,
                    "position": 4
                }
            ]
        }),
        new EventShopHistoryBase(58, <EventShopHistoryModel>{
            "index": 59,
            "name": new GameText("Smol_Pouch"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Smol_Pouch"),
                    "price": 25,
                    "position": 1
                }
            ]
        }),
        new EventShopHistoryBase(59, <EventShopHistoryModel>{
            "index": 60,
            "name": new GameText("A_North_Star"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("A_North_Star"),
                    "price": 60,
                    "position": 5
                }
            ]
        }),
        new EventShopHistoryBase(60, <EventShopHistoryModel>{
            "index": 61,
            "name": new GameText("Organic_Label"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Organic_Label"),
                    "price": 90,
                    "position": 6
                }
            ]
        }),
        new EventShopHistoryBase(61, <EventShopHistoryModel>{
            "index": 62,
            "name": new GameText("Extra_Lumi"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Extra_Lumi"),
                    "price": 50,
                    "position": 2
                }
            ]
        }),
        new EventShopHistoryBase(62, <EventShopHistoryModel>{
            "index": 63,
            "name": new GameText("Menagerie_Shell"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Menagerie_Shell"),
                    "price": 250,
                    "position": 9
                }
            ]
        }),
        new EventShopHistoryBase(63, <EventShopHistoryModel>{
            "index": 64,
            "name": new GameText("Graduate_Thesis"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Graduate_Thesis"),
                    "price": 15,
                    "position": 3
                }
            ]
        }),
        new EventShopHistoryBase(64, <EventShopHistoryModel>{
            "index": 65,
            "name": new GameText("Gilded_Awnings"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Gilded_Awnings"),
                    "price": 120,
                    "position": 7
                }
            ]
        }),
        new EventShopHistoryBase(65, <EventShopHistoryModel>{
            "index": 66,
            "name": new GameText("Full_Kitchen_Simmer"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Full_Kitchen_Simmer"),
                    "price": 190,
                    "position": 10
                }
            ]
        }),
        new EventShopHistoryBase(66, <EventShopHistoryModel>{
            "index": 67,
            "name": new GameText("Slot_of_Friendship"),
            "editions": [
                {
                    "build": "1.24",
                    "event": "SpoopyYes",
                    "eventName": new GameText("The_Wheel"),
                    "edition": "Halloween 2026",
                    "name": new GameText("Slot_of_Friendship"),
                    "price": 200,
                    "position": 11
                }
            ]
        }),
        new EventShopHistoryBase(67, <EventShopHistoryModel>{
            "index": 68,
            "name": new GameText("Sharp_Pickaxe"),
            "editions": [
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Sharp_Pickaxe"),
                    "price": 25,
                    "position": 3
                }
            ]
        }),
        new EventShopHistoryBase(68, <EventShopHistoryModel>{
            "index": 69,
            "name": new GameText("Golden_Vine"),
            "editions": [
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Golden_Vine"),
                    "price": 60,
                    "position": 6
                }
            ]
        }),
        new EventShopHistoryBase(69, <EventShopHistoryModel>{
            "index": 70,
            "name": new GameText("Lil_Sack"),
            "editions": [
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Lil_Sack"),
                    "price": 70,
                    "position": 7
                }
            ]
        }),
        new EventShopHistoryBase(70, <EventShopHistoryModel>{
            "index": 71,
            "name": new GameText("Omega_Balls"),
            "editions": [
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Omega_Balls"),
                    "price": 200,
                    "position": 8
                }
            ]
        }),
        new EventShopHistoryBase(71, <EventShopHistoryModel>{
            "index": 72,
            "name": new GameText("Nametag_Opus"),
            "editions": [
                {
                    "build": "1.27",
                    "event": "Snowgoog",
                    "eventName": new GameText("The_Ticket"),
                    "edition": "Giftmas 2026",
                    "name": new GameText("Nametag_Opus"),
                    "price": 300,
                    "position": 11
                }
            ]
        })    
]
}
