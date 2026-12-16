import { GameText } from '../model/gameText';
import { SneakingFloorModel } from '../model/sneakingFloorModel';
import { SneakingLootModel } from '../model/sneakingLootModel';

export class SneakingFloorBase { constructor(public index: number, public data: SneakingFloorModel) { } }



export const initSneakingFloorRepo = () => {
    return [    
        new SneakingFloorBase(0, <SneakingFloorModel>{
            "floor": 0,
            "doorHp": 1,
            "detection": 0.01,
            "coins": 0,
            "exp": 25,
            "loot": [
                {
                    "item": "NjItem2",
                    "itemName": new GameText("Funky_Hat"),
                    "chance": 0.001
                },
                {
                    "item": "NjItem0",
                    "itemName": new GameText("Straw_Hat"),
                    "chance": 0.1
                }
            ],
            "bossYOffset": 0,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(1, <SneakingFloorModel>{
            "floor": 1,
            "doorHp": 150,
            "detection": 15,
            "coins": 100,
            "exp": 40,
            "loot": [
                {
                    "item": "NjItem0",
                    "itemName": new GameText("Straw_Hat"),
                    "chance": 0.05
                },
                {
                    "item": "NjTr0",
                    "itemName": new GameText("Ninja_Log"),
                    "chance": 0.2
                },
                {
                    "item": "NjTr8",
                    "itemName": new GameText("Smoke_Bomb"),
                    "chance": 0.3
                },
                {
                    "item": "NjItem1",
                    "itemName": new GameText("Wig_Bandana"),
                    "chance": 0.05
                },
                {
                    "item": "NjItem14",
                    "itemName": new GameText("Charcoal_Hat"),
                    "chance": 0.03
                },
                {
                    "item": "NjWep0",
                    "itemName": new GameText("Wood_Nunchaku"),
                    "chance": 0.15
                }
            ],
            "bossYOffset": 0,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(2, <SneakingFloorModel>{
            "floor": 2,
            "doorHp": 800,
            "detection": 80,
            "coins": 300,
            "exp": 150,
            "loot": [
                {
                    "item": "NjItem5",
                    "itemName": new GameText("Gilded_Headband"),
                    "chance": 0.04
                },
                {
                    "item": "NjTr15",
                    "itemName": new GameText("Goodie_Bag"),
                    "chance": 0.15
                },
                {
                    "item": "NjTr13",
                    "itemName": new GameText("Blue_Belt"),
                    "chance": 0.17
                },
                {
                    "item": "NjTr5",
                    "itemName": new GameText("Meteorite"),
                    "chance": 0.2
                },
                {
                    "item": "NjWep1",
                    "itemName": new GameText("Basic_Kunai"),
                    "chance": 0.15
                }
            ],
            "bossYOffset": 13,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(3, <SneakingFloorModel>{
            "floor": 3,
            "doorHp": 5000,
            "detection": 500,
            "coins": 1500,
            "exp": 1150,
            "loot": [
                {
                    "item": "NjItem3",
                    "itemName": new GameText("Reinforced_Headband"),
                    "chance": 0.02
                },
                {
                    "item": "NjItem11",
                    "itemName": new GameText("Guardian_Mane"),
                    "chance": 0.04
                },
                {
                    "item": "NjTr7",
                    "itemName": new GameText("Scroll_of_Power"),
                    "chance": 0.17
                },
                {
                    "item": "NjTr9",
                    "itemName": new GameText("Gold_Coin"),
                    "chance": 0.2
                },
                {
                    "item": "NjWep5",
                    "itemName": new GameText("Bamboo_Nunchaku"),
                    "chance": 0.15
                }
            ],
            "bossYOffset": 19,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(4, <SneakingFloorModel>{
            "floor": 4,
            "doorHp": 25000,
            "detection": 2500,
            "coins": 6000,
            "exp": 2000,
            "loot": [
                {
                    "item": "NjItem9",
                    "itemName": new GameText("Spirited_Mane"),
                    "chance": 0.03
                },
                {
                    "item": "NjItem10",
                    "itemName": new GameText("Fiery_Mane"),
                    "chance": 0.01
                },
                {
                    "item": "NjTr10",
                    "itemName": new GameText("Gold_Eye"),
                    "chance": 0.17
                },
                {
                    "item": "NjTr4",
                    "itemName": new GameText("Silk_Veil"),
                    "chance": 0.2
                },
                {
                    "item": "NjWep2",
                    "itemName": new GameText("Jagged_Kunai"),
                    "chance": 0.15
                }
            ],
            "bossYOffset": 21,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(5, <SneakingFloorModel>{
            "floor": 5,
            "doorHp": 200000,
            "detection": 8000,
            "coins": 17500,
            "exp": 14000,
            "loot": [
                {
                    "item": "NjItem12",
                    "itemName": new GameText("Fanned_Blossomage"),
                    "chance": 0.04
                },
                {
                    "item": "NjTr14",
                    "itemName": new GameText("Green_Belt"),
                    "chance": 0.17
                },
                {
                    "item": "NjTr11",
                    "itemName": new GameText("Gold_Coupon"),
                    "chance": 0.2
                },
                {
                    "item": "NjWep6",
                    "itemName": new GameText("Charcoal_Nunchaku"),
                    "chance": 0.15
                }
            ],
            "bossYOffset": 22,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(6, <SneakingFloorModel>{
            "floor": 6,
            "doorHp": 1500000,
            "detection": 40000,
            "coins": 60000,
            "exp": 25000,
            "loot": [
                {
                    "item": "NjItem4",
                    "itemName": new GameText("Shogun_Helmet"),
                    "chance": 0.03
                },
                {
                    "item": "NjTr18",
                    "itemName": new GameText("Gold_Dagger"),
                    "chance": 0.17
                },
                {
                    "item": "NjTr1",
                    "itemName": new GameText("Taunting_Mark"),
                    "chance": 0.2
                },
                {
                    "item": "NjWep3",
                    "itemName": new GameText("Serrated_Kunai"),
                    "chance": 0.15
                }
            ],
            "bossYOffset": 10,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(7, <SneakingFloorModel>{
            "floor": 7,
            "doorHp": 20000000,
            "detection": 170000,
            "coins": 170000,
            "exp": 170000,
            "loot": [
                {
                    "item": "NjItem13",
                    "itemName": new GameText("Dainty_Brim"),
                    "chance": 0.02
                },
                {
                    "item": "NjTr2",
                    "itemName": new GameText("Yellow_Belt"),
                    "chance": 0.17
                },
                {
                    "item": "NjGl0",
                    "itemName": new GameText("Leather_Gloves"),
                    "chance": 0.08
                },
                {
                    "item": "NjTr6",
                    "itemName": new GameText("Shiny_Smoke"),
                    "chance": 0.2
                },
                {
                    "item": "NjWep7",
                    "itemName": new GameText("Ignited_Nunchaku"),
                    "chance": 0.15
                }
            ],
            "bossYOffset": 21,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(8, <SneakingFloorModel>{
            "floor": 8,
            "doorHp": 100000000,
            "detection": 800000,
            "coins": 800000,
            "exp": 200000,
            "loot": [
                {
                    "item": "NjItem6",
                    "itemName": new GameText("Bamboo_Hat"),
                    "chance": 0.005
                },
                {
                    "item": "NjTr12",
                    "itemName": new GameText("Gold_Scroll"),
                    "chance": 0.17
                },
                {
                    "item": "NjTr16",
                    "itemName": new GameText("Lotus_Flower"),
                    "chance": 0.23
                },
                {
                    "item": "NjWep4",
                    "itemName": new GameText("Damascus_Kunai"),
                    "chance": 0.15
                }
            ],
            "bossYOffset": 17,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(9, <SneakingFloorModel>{
            "floor": 9,
            "doorHp": 2000000000,
            "detection": 3000000,
            "coins": 4000000,
            "exp": 2250000,
            "loot": [
                {
                    "item": "NjItem7",
                    "itemName": new GameText("Festive_Beast_Mask"),
                    "chance": 0.001
                },
                {
                    "item": "NjGl1",
                    "itemName": new GameText("Chainmail_Gloves"),
                    "chance": 0.05
                },
                {
                    "item": "NjTr17",
                    "itemName": new GameText("Rosaries"),
                    "chance": 0.21
                },
                {
                    "item": "NjWep8",
                    "itemName": new GameText("Spiral_Nunchaku"),
                    "chance": 0.15
                }
            ],
            "bossYOffset": 15,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(10, <SneakingFloorModel>{
            "floor": 10,
            "doorHp": 40000000000,
            "detection": 10000000,
            "coins": 15000000,
            "exp": 5000000,
            "loot": [
                {
                    "item": "NjItem8",
                    "itemName": new GameText("Heiress_Headdress"),
                    "chance": 0.0005
                },
                {
                    "item": "NjGl2",
                    "itemName": new GameText("Thundergloves"),
                    "chance": 0.04
                },
                {
                    "item": "NjTr3",
                    "itemName": new GameText("Strange_Comb"),
                    "chance": 0.2
                }
            ],
            "bossYOffset": 8,
            "doorXOffset": 0
        }),
        new SneakingFloorBase(11, <SneakingFloorModel>{
            "floor": 11,
            "doorHp": 45000000000000,
            "detection": 20000000,
            "coins": 60000000,
            "exp": 25000000,
            "loot": [
                {
                    "item": "NjItem2",
                    "itemName": new GameText("Funky_Hat"),
                    "chance": 0.0001
                },
                {
                    "item": "NjTr19",
                    "itemName": new GameText("Black_Belt"),
                    "chance": 0.2
                }
            ],
            "bossYOffset": 18,
            "doorXOffset": 0
        })    
]
}
