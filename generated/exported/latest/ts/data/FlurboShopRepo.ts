import { FlurboShopModel } from '../model/flurboShopModel';

export class FlurboShopBase { constructor(public index: number, public data: FlurboShopModel) { } }



export const initFlurboShopRepo = () => {
    return [    
        new FlurboShopBase(0, <FlurboShopModel>{
            "intId": "Key0",
            "cost": 50,
            "noPurchases": 0,
            "displayName": "Mini Keychain",
            "description": "Gives you a random Tier 1 Keychain, equipped in the Specials tab. Click the arrow below your equipment!"
        }),
        new FlurboShopBase(1, <FlurboShopModel>{
            "intId": "Key1",
            "cost": 500,
            "noPurchases": 0,
            "displayName": "Average Keychain",
            "description": "Gives you a random Tier 2 Keychain. The balloon animal keychain is my favorite!"
        }),
        new FlurboShopBase(2, <FlurboShopModel>{
            "intId": "Key2",
            "cost": 3000,
            "noPurchases": 0,
            "displayName": "Deluxe Keychain",
            "description": "Gives you a random Tier 3 Keychain. Good luck, hope you get the one you want!"
        }),
        new FlurboShopBase(3, <FlurboShopModel>{
            "intId": "Key3",
            "cost": 1000000,
            "noPurchases": 0,
            "displayName": "No Keychain",
            "description": "There's nothing here, and won't be for many many months. Don't buy this, you'll get no keychain!"
        }),
        new FlurboShopBase(4, <FlurboShopModel>{
            "intId": "TalentBook1",
            "cost": 15,
            "noPurchases": 0,
            "displayName": "Supersource Talent",
            "description": "Gives you this star talent book with random Max Lv between 1 and 100."
        }),
        new FlurboShopBase(5, <FlurboShopModel>{
            "intId": "TalentBook1",
            "cost": 50,
            "noPurchases": 1,
            "displayName": "Dungeonic Damage Talent",
            "description": "Gives you this star talent book with random Max Lv between 1 and 100."
        }),
        new FlurboShopBase(6, <FlurboShopModel>{
            "intId": "TalentBook1",
            "cost": 80,
            "noPurchases": 1,
            "displayName": "Milkyway Candies Talent",
            "description": "Gives you this star talent book with random Max Lv between 1 and 100."
        }),
        new FlurboShopBase(7, <FlurboShopModel>{
            "intId": "TalentBook1",
            "cost": 200,
            "noPurchases": 1,
            "displayName": "Action Frenzy Talent",
            "description": "Gives you this star talent book with random Max Lv between 1 and 100."
        }),
        new FlurboShopBase(8, <FlurboShopModel>{
            "intId": "TalentBook1",
            "cost": 400,
            "noPurchases": 1,
            "displayName": "Mega Crit Talent",
            "description": "Gives you this star talent book with random Max Lv between 1 and 100."
        }),
        new FlurboShopBase(9, <FlurboShopModel>{
            "intId": "EquipmentPendant19",
            "cost": 30,
            "noPurchases": 0,
            "displayName": "Cedar Pendant",
            "description": "This pendant requires Class lv. 20 to equip, and provides good accuracy."
        }),
        new FlurboShopBase(10, <FlurboShopModel>{
            "intId": "EquipmentPendant20",
            "cost": 125,
            "noPurchases": 1,
            "displayName": "Fishhead Pendant",
            "description": "This pendant requires Class lv. 40 to equip, and draws in fish like no other."
        }),
        new FlurboShopBase(11, <FlurboShopModel>{
            "intId": "EquipmentPendant21",
            "cost": 600,
            "noPurchases": 1,
            "displayName": "Deathly Cluster Pendant",
            "description": "This pendant requires Class lv. 80 to equip, and it reeks of both life and death."
        }),
        new FlurboShopBase(12, <FlurboShopModel>{
            "intId": "EquipmentPendant22",
            "cost": 2500,
            "noPurchases": 1,
            "displayName": "Hallowed Tail Pendant",
            "description": "This pendant requires Class lv. 110 to equip, and monsters nearby shudder at the sight of it."
        }),
        new FlurboShopBase(13, <FlurboShopModel>{
            "intId": "EquipmentPendant23",
            "cost": 12500,
            "noPurchases": 1,
            "displayName": "Persephone's Bouquet",
            "description": "This pendant requires Class lv. 140 to equip, and makes you at one with nature and all its splendor."
        }),
        new FlurboShopBase(14, <FlurboShopModel>{
            "intId": "EquipmentRings21",
            "cost": 20,
            "noPurchases": 0,
            "displayName": "Elf Twist Ring",
            "description": "This ring requires Class Lv. 15 to equip, and provides good defence."
        }),
        new FlurboShopBase(15, <FlurboShopModel>{
            "intId": "EquipmentRings20",
            "cost": 80,
            "noPurchases": 1,
            "displayName": "Rex Ring",
            "description": "This ring requires Class Lv. 40 to equip, and boosts skill efficiency."
        }),
        new FlurboShopBase(16, <FlurboShopModel>{
            "intId": "EquipmentRings19",
            "cost": 400,
            "noPurchases": 1,
            "displayName": "Bejeweled Ring",
            "description": "This ring requires Class Lv. 70 to equip, and gives bonus experience."
        }),
        new FlurboShopBase(17, <FlurboShopModel>{
            "intId": "EquipmentRings22",
            "cost": 2000,
            "noPurchases": 1,
            "displayName": "Tenacity Ring",
            "description": "This ring requires Class Lv. 120 to equip, and has great damage stats."
        }),
        new FlurboShopBase(18, <FlurboShopModel>{
            "intId": "EquipmentRings18",
            "cost": 10000,
            "noPurchases": 1,
            "displayName": "The Emperor King's Black Opal",
            "description": "This ring requires Class Lv. 150 to equip, and has the greatest stats."
        })    
]
}
