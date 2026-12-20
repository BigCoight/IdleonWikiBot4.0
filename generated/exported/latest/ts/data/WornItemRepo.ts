import { WornTotalEnum } from '../enum/wornTotalEnum';
import { WornItemModel } from '../model/wornItemModel';

export class WornItemBase { constructor(public index: number, public data: WornItemModel) { } }



export const initWornItemRepo = () => {
    return [    
        new WornItemBase(0, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats1",
            "name": "Farmer Brim",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 1,
                "WIS": 1,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj15",
            "name": "Slime Cap",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 4,
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(2, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHatsBeg1",
            "name": "Ice Cream Sundae",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 10,
                "Defence": 2
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(3, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats61",
            "name": "Mark of Member",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 20,
                "Defence": 50
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(4, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats15",
            "name": "Leather Cap",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "Defence": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(5, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats5",
            "name": "White Headband",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(6, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats6",
            "name": "Green Headband",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 4,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(7, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats7",
            "name": "Red Headband",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(8, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats8",
            "name": "Purple Tupacband",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 2,
                "WIS": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(9, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats9",
            "name": "Yellow Headband",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 2,
                "WIS": 3,
                "LUK": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(10, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats10",
            "name": "Pink Headband",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "LUK": 4
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(11, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats11",
            "name": "Grey Beret",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(12, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats12",
            "name": "Traffic Cone",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(13, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats13",
            "name": "Propeller Cap",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(14, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats14",
            "name": "Baseball Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(15, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj14",
            "name": "Trojan Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(16, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj16",
            "name": "Demon Horns",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3000,
                "AGI": 3000,
                "WIS": 3000,
                "LUK": 3000,
                "Defence": 10000,
                "Weapon_Power": 400
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(17, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats4Choppin",
            "name": "Stump Prop",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 3,
                "LUK": 4,
                "Defence": 2,
                "Choppin_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(18, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats17",
            "name": "Copper Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "Defence": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(19, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats18",
            "name": "Iron Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "Defence": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(20, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats28",
            "name": "Gold Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 7,
                "AGI": 7,
                "WIS": 7,
                "Defence": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(21, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats22",
            "name": "Amarok Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "LUK": 4,
                "Defence": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(22, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats19",
            "name": "Platinum Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 9,
                "AGI": 9,
                "WIS": 9,
                "Defence": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(23, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats53",
            "name": "Dementia Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "AGI": 12,
                "WIS": 12,
                "LUK": 12,
                "Defence": 34
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(24, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats52",
            "name": "Efaunt Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 8,
                "AGI": 8,
                "WIS": 8,
                "LUK": 8,
                "Defence": 38,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(25, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats54",
            "name": "Void Imperium Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 15,
                "AGI": 15,
                "WIS": 15,
                "LUK": 15,
                "Defence": 46
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(26, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats68",
            "name": "Chizoar Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "AGI": 20,
                "WIS": 20,
                "Defence": 60,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(27, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats70",
            "name": "Lustre Veil",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 22,
                "AGI": 22,
                "WIS": 22,
                "LUK": 22,
                "Defence": 72
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(28, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats71",
            "name": "Diabolical Headcase",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 30,
                "AGI": 30,
                "WIS": 30,
                "LUK": 30,
                "Defence": 90,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(29, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats74",
            "name": "Thin Veil of The Troll",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 35,
                "AGI": 35,
                "WIS": 35,
                "LUK": 35,
                "Defence": 100,
                "Weapon_Power": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(30, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats77",
            "name": "Magma Core Headdress",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 40,
                "AGI": 40,
                "WIS": 40,
                "LUK": 40,
                "Defence": 125,
                "Weapon_Power": 9
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(31, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats83",
            "name": "Skulled Helmet of the Divine",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 50,
                "AGI": 50,
                "WIS": 50,
                "LUK": 50,
                "Defence": 160,
                "Weapon_Power": 12
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(32, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats105",
            "name": "Marbiglass Headdress",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 58,
                "AGI": 58,
                "WIS": 58,
                "LUK": 58,
                "Defence": 175,
                "Weapon_Power": 14
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(33, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats106",
            "name": "Crown of the Gods",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 65,
                "AGI": 65,
                "WIS": 65,
                "LUK": 65,
                "Defence": 210,
                "Weapon_Power": 18
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(34, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats119",
            "name": "Emperor Kabuto",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 80,
                "AGI": 80,
                "WIS": 80,
                "LUK": 80,
                "Defence": 270,
                "Weapon_Power": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(35, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats123",
            "name": "Prehistoric Battlehair",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 140,
                "AGI": 140,
                "WIS": 140,
                "LUK": 140,
                "Defence": 450,
                "Weapon_Power": 32
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(36, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats151",
            "name": "Brimstone Fullhelm",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 210,
                "AGI": 210,
                "WIS": 210,
                "LUK": 210,
                "Defence": 600,
                "Weapon_Power": 50
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(37, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats84",
            "name": "The Crow Perch",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1,
                "Weapon_Power": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(38, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats21",
            "name": "Birthday Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 5,
                "Defence": 10
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(39, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats23",
            "name": "Farmer Brimer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 4,
                "WIS": 2,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(40, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats25",
            "name": "Bored Beanie",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 7,
                "LUK": 3,
                "Defence": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(41, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats107",
            "name": "Shiny Bored Beanie",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 100,
                "Weapon_Power": 20
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(42, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats2",
            "name": "Royal Turban",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 15,
                "Defence": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(43, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats27",
            "name": "Paper Boat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "WIS": 10,
                "Defence": 12
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(44, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats29",
            "name": "Alien Headband",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 3,
                "WIS": 11,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(45, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats30",
            "name": "Cowbo Galloneer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(46, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats39",
            "name": "Grandma Disguise",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 15,
                "Defence": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(47, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats42",
            "name": "Santa Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(48, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats111",
            "name": "Epic Santa Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Defence": 15,
                "Weapon_Power": 2
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(49, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats44",
            "name": "Jar",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(50, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats51",
            "name": "Big Pretty Bow",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(51, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats55",
            "name": "Steam Cap",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(52, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats108",
            "name": "3rd Anniversary Ice Cream Topper",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 2
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(53, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats56",
            "name": "Bunny Ears",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 4
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(54, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats63",
            "name": "Summer Shell",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 4
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(55, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats64",
            "name": "Nuget Cake Fedora",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 10,
                "Weapon_Power": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(56, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats66",
            "name": "Honker Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 60,
                "Weapon_Power": 2
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(57, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats67",
            "name": "Acorn Topper",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "Defence": 30
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(58, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats72",
            "name": "Nondescript Game Show Host Hair",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 25,
                "AGI": 40,
                "LUK": 50,
                "Weapon_Power": 100
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(59, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats73",
            "name": "Engineer Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "WIS": 4,
                "Defence": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(60, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats75",
            "name": "Apple Launch Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3,
                "Weapon_Power": 3
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(61, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats76",
            "name": "Funny Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 10,
                "Weapon_Power": 3
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(62, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats78",
            "name": "Meteorhead",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 5,
                "Weapon_Power": 3
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(63, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats79",
            "name": "Ice Guard Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 5,
                "Weapon_Power": 3
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(64, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats20",
            "name": "Militia Helm",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 7,
                "AGI": 2,
                "Defence": 11
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(65, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj13",
            "name": "Viking Cap",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 13,
                "WIS": 3,
                "Defence": 21
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(66, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats58",
            "name": "Murmillo Helm",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "WIS": 10,
                "Defence": 55,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(67, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats3",
            "name": "Thief Hood",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 6,
                "Defence": 9
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(68, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats41",
            "name": "Sleek Coif",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 12,
                "Defence": 18
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(69, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats59",
            "name": "Conquistador Plume",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 7,
                "AGI": 23,
                "Defence": 47,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(70, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats16",
            "name": "Top Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 8,
                "LUK": 1,
                "Defence": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(71, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats26",
            "name": "Witch Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 1,
                "WIS": 16,
                "Defence": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(72, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats60",
            "name": "Adornment of the High Priest",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 5,
                "WIS": 25,
                "Defence": 40,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(73, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching1",
            "name": "Boxing Gloves",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "LUK": 2,
                "Weapon_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(74, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching2",
            "name": "The Stingers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "LUK": 5,
                "Weapon_Power": 11
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(75, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching3",
            "name": "Bandage Wraps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "LUK": 10,
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(76, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching4",
            "name": "Uninflated Glove",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 13,
                "Weapon_Power": 27
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(77, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching5",
            "name": "Eclectic Ordeal",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 17,
                "Weapon_Power": 32
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(78, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching6",
            "name": "Knuckle Sabers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 21,
                "Weapon_Power": 38
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(79, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching7",
            "name": "Diabolical Gauntlet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 30,
                "Weapon_Power": 45
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(80, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching8",
            "name": "Molten Core Knucklers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 40,
                "Weapon_Power": 55
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(81, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching9",
            "name": "Crackled Skull Destroyer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 52,
                "Weapon_Power": 66
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(82, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching10",
            "name": "Pentastud Slapper",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 65,
                "Weapon_Power": 75
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(83, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching11",
            "name": "Mittens of the Gods",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 82,
                "Weapon_Power": 90
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(84, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching12",
            "name": "Talon of the Hawk",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 100,
                "Weapon_Power": 110
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(85, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPunching13",
            "name": "Brimstone Bruisers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 125,
                "Weapon_Power": 135
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(86, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj1",
            "name": "Wooden Spear",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "WIS": 1,
                "Weapon_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(87, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj7",
            "name": "Steel Axe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 7,
                "WIS": 3,
                "Weapon_Power": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(88, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj3",
            "name": "Royal Bayonet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "WIS": 2,
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(89, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword1",
            "name": "Enforced Slasher",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 11,
                "WIS": 4,
                "Weapon_Power": 26
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(90, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword2",
            "name": "The Ice Breaker",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 13,
                "WIS": 6,
                "Weapon_Power": 33
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(91, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword3",
            "name": "Deuscythe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "Weapon_Power": 40
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(92, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword4",
            "name": "Slimsharp Fin",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 24,
                "Weapon_Power": 48
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(93, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword5",
            "name": "Diabolical Flesh Ripper",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 30,
                "Weapon_Power": 58
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(94, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword6",
            "name": "Magma Maul",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 40,
                "Weapon_Power": 70
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(95, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword7",
            "name": "Skull Lance",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 52,
                "Weapon_Power": 85
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(96, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword8",
            "name": "Elegant Spear",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 65,
                "Weapon_Power": 97
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(97, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword9",
            "name": "Massive Godbreaker",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 80,
                "Weapon_Power": 112
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(98, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword10",
            "name": "Sabertoothed Gorehacker",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 120,
                "Weapon_Power": 140
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(99, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentSword11",
            "name": "Brimstone Warraxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 175,
                "Weapon_Power": 180
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(100, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj4",
            "name": "Frozen Impaler",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 2,
                "WIS": 9,
                "LUK": 2,
                "Weapon_Power": 66
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(101, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj5",
            "name": "Blood Screamer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 15,
                "WIS": 5,
                "LUK": 5,
                "Weapon_Power": 87
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(102, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj8",
            "name": "Flaming Katana",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 6,
                "LUK": 8,
                "Weapon_Power": 36
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(103, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj9",
            "name": "Emerald Eizon",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 3,
                "LUK": 2,
                "Weapon_Power": 45
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(104, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj10",
            "name": "Stalagmite",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 5,
                "WIS": 6,
                "Weapon_Power": 55
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(105, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWeapons1",
            "name": "Iron Sword",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "LUK": 1,
                "Weapon_Power": 32
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(106, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TestObj2",
            "name": "Steel Spear",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "WIS": 3,
                "LUK": 1,
                "Weapon_Power": 40
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(107, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows1",
            "name": "Wooden Bow",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 3,
                "Weapon_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(108, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows3",
            "name": "Birch Longbow",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 5,
                "Weapon_Power": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(109, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows4",
            "name": "Carrot Launcher",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 8,
                "Weapon_Power": 22
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(110, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows5",
            "name": "Spiked Menace",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 8,
                "LUK": 3,
                "Weapon_Power": 17
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(111, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows6",
            "name": "Pharaoh Bow",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 13,
                "Weapon_Power": 23
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(112, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows7",
            "name": "Blizzard Bow",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 15,
                "Weapon_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(113, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows8",
            "name": "Blackhole Bow",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 13,
                "Weapon_Power": 36
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(114, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows9",
            "name": "Shardsure Leif",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "AGI": 16,
                "Weapon_Power": 44
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(115, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows10",
            "name": "Diabolical Continuit",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 14,
                "AGI": 20,
                "Weapon_Power": 54
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(116, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows11",
            "name": "Sediment Core Grunkler",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "AGI": 30,
                "Weapon_Power": 65
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(117, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows12",
            "name": "Spine Tingler Sniper",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 25,
                "AGI": 41,
                "Weapon_Power": 80
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(118, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows13",
            "name": "Pristine Longbow",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 30,
                "AGI": 52,
                "Weapon_Power": 95
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(119, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows14",
            "name": "Doublestring Godshooter",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 37,
                "AGI": 70,
                "Weapon_Power": 110
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(120, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows15",
            "name": "Raptor Shardslinger",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 50,
                "AGI": 115,
                "Weapon_Power": 140
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(121, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBows16",
            "name": "Brimstone Launcher",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 75,
                "AGI": 160,
                "Weapon_Power": 180
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(122, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands1",
            "name": "Gnarled Wand",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 4,
                "Weapon_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(123, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands2",
            "name": "Quarterstaff",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 9,
                "Weapon_Power": 16
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(124, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands5",
            "name": "Starlight",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 1,
                "WIS": 11,
                "Weapon_Power": 23
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(125, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands6",
            "name": "Crows Nest",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 5,
                "WIS": 9,
                "Weapon_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(126, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands3",
            "name": "Spriggly Storm",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 15,
                "LUK": 1,
                "Weapon_Power": 36
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(127, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands7",
            "name": "Grey Gatsby",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 10,
                "WIS": 13,
                "LUK": 1,
                "Weapon_Power": 43
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(128, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands8",
            "name": "Skullslip Hallow",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 12,
                "WIS": 18,
                "Weapon_Power": 51
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(129, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands9",
            "name": "Diabolical Opticule",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 13,
                "WIS": 25,
                "Weapon_Power": 61
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(130, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands10",
            "name": "Cattle Core Soothsayer Staff",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 20,
                "WIS": 35,
                "Weapon_Power": 75
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(131, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands11",
            "name": "Staff of the Undead Plague",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 23,
                "WIS": 54,
                "Weapon_Power": 94
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(132, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands12",
            "name": "Sparky Marble Staff",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 30,
                "WIS": 70,
                "Weapon_Power": 108
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(133, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands13",
            "name": "Magnifique Godcaster",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 40,
                "WIS": 80,
                "Weapon_Power": 125
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(134, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands14",
            "name": "Beastly Orblauncher",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 50,
                "WIS": 140,
                "Weapon_Power": 152
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(135, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands15",
            "name": "Brimstone Aegistaff",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 75,
                "WIS": 200,
                "Weapon_Power": 193
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(136, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWands4",
            "name": "Microphone",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 5,
                "WIS": 9,
                "Weapon_Power": 13
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(137, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts1",
            "name": "Orange Tee",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(138, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts17",
            "name": "MCR Tshirt",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 8,
                "Defence": 1,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(139, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts19",
            "name": "Planktop",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(140, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts20",
            "name": "Hide Shirt",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(141, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts24",
            "name": "Green Tee",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 3,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(142, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts25",
            "name": "Purple Tee",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 3,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(143, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts2",
            "name": "Blue Tee",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 5,
                "WIS": 5,
                "Defence": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(144, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts16",
            "name": "Spore Tee",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 3,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(145, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts3",
            "name": "Black Tee",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(146, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts4",
            "name": "Tanned Hide",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(147, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts7",
            "name": "Molten Chest",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(148, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts8",
            "name": "REPLACE ME",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(149, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts9",
            "name": "REPLACE ME",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(150, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts21",
            "name": "Tattered Cloth",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 8,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(151, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts10",
            "name": "Fur Shirt",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 9,
                "Defence": 13
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(152, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts11",
            "name": "Copper Platebody",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "Defence": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(153, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts12",
            "name": "Iron Platebody",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "Defence": 16
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(154, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts13",
            "name": "Gold Platebody",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "Defence": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(155, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts18",
            "name": "Amarok Bodyplate",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 7,
                "AGI": 7,
                "WIS": 7,
                "Defence": 25,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(156, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts14",
            "name": "Platinum Platbody",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 8,
                "AGI": 8,
                "WIS": 8,
                "Defence": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(157, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts40",
            "name": "Mining Overalls",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "AGI": 10,
                "Defence": 19
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(158, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts5",
            "name": "Studded Hide",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "WIS": 4,
                "Defence": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(159, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts23",
            "name": "Feral Leathering",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 12,
                "Defence": 19
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(160, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts22",
            "name": "Furled Robes",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 1,
                "WIS": 13,
                "Defence": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(161, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts15",
            "name": "Dementia Body",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "Defence": 40
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(162, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts26",
            "name": "Efaunt Ribcage",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "Defence": 50
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(163, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts27",
            "name": "Void Imperium Platebody",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 13,
                "AGI": 13,
                "WIS": 13,
                "Defence": 55
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(164, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts31",
            "name": "Member Hoodie",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 25,
                "Defence": 40
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(165, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts28",
            "name": "Damascus Plates",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 17,
                "WIS": 5,
                "Defence": 60
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(166, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts29",
            "name": "Evergreen Wraps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 19,
                "Defence": 53
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(167, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts30",
            "name": "Elegantine Robes",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 1,
                "WIS": 23,
                "Defence": 47
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(168, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts6",
            "name": "Chizoar Bodyplate",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 15,
                "AGI": 15,
                "WIS": 15,
                "Defence": 70
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(169, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts32",
            "name": "Lustre Chestplate",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 16,
                "AGI": 16,
                "WIS": 16,
                "LUK": 16,
                "Defence": 80
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(170, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts33",
            "name": "Diabolical Abdomen",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "AGI": 20,
                "WIS": 20,
                "LUK": 20,
                "Defence": 90
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(171, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts34",
            "name": "Trollish Garb",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 24,
                "AGI": 24,
                "WIS": 24,
                "LUK": 24,
                "Defence": 100,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(172, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts35",
            "name": "Magma Core Wavemaille",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 30,
                "AGI": 30,
                "WIS": 30,
                "LUK": 30,
                "Defence": 115,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(173, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts36",
            "name": "Serrated Chest of the Divine",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 40,
                "AGI": 40,
                "WIS": 40,
                "LUK": 40,
                "Defence": 135,
                "Weapon_Power": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(174, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts37",
            "name": "Marbiglass Tunic",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 45,
                "AGI": 45,
                "WIS": 45,
                "LUK": 45,
                "Defence": 170,
                "Weapon_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(175, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts38",
            "name": "Robe of the Gods",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 60,
                "AGI": 60,
                "WIS": 60,
                "LUK": 60,
                "Defence": 220,
                "Weapon_Power": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(176, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts39",
            "name": "Emperor Sokutai Ho",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 75,
                "AGI": 75,
                "WIS": 75,
                "LUK": 75,
                "Defence": 300,
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(177, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts41",
            "name": "Prehistoric Parka",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 130,
                "AGI": 130,
                "WIS": 130,
                "LUK": 130,
                "Defence": 400,
                "Weapon_Power": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(178, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShirts42",
            "name": "Brimstone Armament",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 200,
                "AGI": 200,
                "WIS": 200,
                "LUK": 200,
                "Defence": 500,
                "Weapon_Power": 40
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(179, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants1",
            "name": "Torn Jeans",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 2,
                "WIS": 1,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(180, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants2",
            "name": "Copper Platelegs",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "Defence": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(181, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants3",
            "name": "Iron Platelegs",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "Defence": 11
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(182, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants4",
            "name": "Gold Platelegs",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "Defence": 16
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(183, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants17",
            "name": "Amarok Hinds",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "Defence": 18
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(184, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants5",
            "name": "Platinum Shins",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "AGI": 6,
                "WIS": 6,
                "Defence": 23
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(185, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants6",
            "name": "Dementia Shins",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 7,
                "AGI": 7,
                "WIS": 7,
                "Defence": 28
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(186, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants20",
            "name": "Efaunt Hipilium",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "Defence": 32
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(187, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants21",
            "name": "Void Imperium Shardshins",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 9,
                "AGI": 9,
                "WIS": 9,
                "Defence": 38
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(188, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants7",
            "name": "Gilded Pilates",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(189, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants10",
            "name": "Give Up On Life Pants",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 6,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(190, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants11",
            "name": "Yellow Belt Ninja Pants",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(191, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants12",
            "name": "Merchantile Pants",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(192, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants13",
            "name": "Ancient Leggings",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(193, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants14",
            "name": "Forensic Leggings",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(194, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants15",
            "name": "Bleached Designer Wode Patch Pants",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 3,
                "WIS": 7,
                "Defence": 11
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(195, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants16",
            "name": "Adam's Leaf",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "WIS": 13,
                "Defence": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(196, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants18",
            "name": "Dirty Coal Miner Baggy Soot Pants",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 7,
                "Defence": 12
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(197, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants19",
            "name": "Trimmed Rune Platelegs",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 2,
                "Defence": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(198, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants22",
            "name": "Fishing Overalls",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 8,
                "Defence": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(199, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants23",
            "name": "Bandito Pantaloon",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 9,
                "Defence": 14
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(200, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants9",
            "name": "Chizoar Scaled Leggings",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 13,
                "AGI": 13,
                "WIS": 13,
                "Defence": 52
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(201, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants24",
            "name": "Lustre Scales",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 14,
                "AGI": 14,
                "WIS": 14,
                "LUK": 14,
                "Defence": 54
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(202, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants25",
            "name": "Diabolical Trimed Leg Guards",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 18,
                "AGI": 18,
                "WIS": 18,
                "LUK": 18,
                "Defence": 65
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(203, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants8",
            "name": "Twisted Scales",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 25,
                "AGI": 25,
                "WIS": 25,
                "LUK": 25,
                "Defence": 70,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(204, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants26",
            "name": "Magma Core Battleskirt",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 32,
                "AGI": 32,
                "WIS": 32,
                "LUK": 32,
                "Defence": 95,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(205, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants27",
            "name": "Spiked Leggings of the Divine",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 45,
                "AGI": 45,
                "WIS": 45,
                "LUK": 45,
                "Defence": 112,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(206, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants29",
            "name": "Marbiglass Legplates",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 50,
                "AGI": 50,
                "WIS": 50,
                "LUK": 50,
                "Defence": 140,
                "Weapon_Power": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(207, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants30",
            "name": "Tatters of the Gods",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 55,
                "AGI": 55,
                "WIS": 55,
                "LUK": 55,
                "Defence": 190,
                "Weapon_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(208, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants31",
            "name": "Emperor Zubon",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 65,
                "AGI": 65,
                "WIS": 65,
                "LUK": 65,
                "Defence": 250,
                "Weapon_Power": 13
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(209, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants32",
            "name": "Prehistoric Pantaloons",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 120,
                "AGI": 120,
                "WIS": 120,
                "LUK": 120,
                "Defence": 300,
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(210, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPants33",
            "name": "Brimstone Stronguards",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 190,
                "AGI": 190,
                "WIS": 190,
                "LUK": 190,
                "Defence": 375,
                "Weapon_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(211, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes1",
            "name": "Copper Boots",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 2,
                "Defence": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(212, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes9",
            "name": "Flip Flops",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(213, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes10",
            "name": "Flap Flops",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(214, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes11",
            "name": "Floop Flops",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(215, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes12",
            "name": "Flux Flops",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 3,
                "LUK": 8,
                "Defence": 40
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(216, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes15",
            "name": "Iron Boots",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(217, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes3",
            "name": "Gold Boots",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Defence": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(218, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes20",
            "name": "Amarok Paws",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "Defence": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(219, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes4",
            "name": "Platinum Boots",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(220, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes5",
            "name": "Dementia Boots",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 7,
                "AGI": 7,
                "WIS": 7,
                "LUK": 7,
                "Defence": 22
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(221, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes21",
            "name": "Efaunts Broken Ankles",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "Defence": 18
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(222, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes22",
            "name": "Void Imperium Kicks",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 9,
                "AGI": 9,
                "WIS": 9,
                "LUK": 9,
                "Defence": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(223, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes6",
            "name": "Hermes Boots",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(224, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes7",
            "name": "Goo Galoshes",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(225, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes8",
            "name": "Yeti Walkers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(226, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes13",
            "name": "Gaia Shoes",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(227, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes14",
            "name": "Cauldrunners",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 12,
                "Defence": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(228, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes16",
            "name": "Cavern Trekkers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "WIS": 1,
                "Defence": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(229, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes17",
            "name": "Logger Heels",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 7,
                "Defence": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(230, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes18",
            "name": "Angler Boots",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "Defence": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(231, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes19",
            "name": "Bandito Boots",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 6,
                "Defence": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(232, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes2",
            "name": "Eyern Boots",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(233, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes23",
            "name": "Chizoar Walkers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "AGI": 12,
                "WIS": 12,
                "LUK": 12,
                "Defence": 48
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(234, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes26",
            "name": "Rough Rockers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 13,
                "WIS": 1,
                "Defence": 32
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(235, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes27",
            "name": "Fiberous Footings",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 14,
                "Defence": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(236, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes28",
            "name": "Deep Sea Galoshes",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "Defence": 29
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(237, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes29",
            "name": "Spaggy Westerados",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 13,
                "Defence": 29
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(238, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes30",
            "name": "Cooking Clogs",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 40
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(239, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes31",
            "name": "Chef Hat Shoes",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 45
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(240, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes32",
            "name": "Laboratory Scrubs",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(241, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes33",
            "name": "Sheek Scrubs",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(242, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes39",
            "name": "Divvy Slippers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 5,
                "WIS": 12
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(243, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes24",
            "name": "Lustre Shieldshoe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 13,
                "AGI": 13,
                "WIS": 13,
                "LUK": 13,
                "Defence": 50
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(244, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes25",
            "name": "Diabolical Toe Tips",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 17,
                "AGI": 17,
                "WIS": 17,
                "LUK": 17,
                "Defence": 60
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(245, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes34",
            "name": "Soles of the Troll",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 22,
                "AGI": 22,
                "WIS": 22,
                "LUK": 22,
                "Defence": 65,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(246, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes35",
            "name": "Magma Core Lavarunners",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 28,
                "AGI": 28,
                "WIS": 28,
                "LUK": 28,
                "Defence": 90,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(247, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes36",
            "name": "Devious Slippers of the Divine",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 38,
                "AGI": 38,
                "WIS": 38,
                "LUK": 38,
                "Defence": 100,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(248, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes37",
            "name": "Marbiglass Soles",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 43,
                "AGI": 43,
                "WIS": 43,
                "LUK": 43,
                "Defence": 110,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(249, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes38",
            "name": "Drip of the Gods",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 57,
                "AGI": 57,
                "WIS": 57,
                "LUK": 57,
                "Defence": 120,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(250, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes40",
            "name": "Emperor Geta",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 70,
                "AGI": 70,
                "WIS": 70,
                "LUK": 70,
                "Defence": 150,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(251, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes41",
            "name": "Prehistoric Bracers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 100,
                "AGI": 100,
                "WIS": 100,
                "LUK": 100,
                "Defence": 250,
                "Weapon_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(252, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentShoes42",
            "name": "Brimstone Battleboots",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 150,
                "AGI": 150,
                "WIS": 150,
                "LUK": 150,
                "Defence": 350,
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(253, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant1",
            "name": "Mint Icey",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(254, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant2",
            "name": "Strawbu Icey",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(255, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant3",
            "name": "Rok Road Icey",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 2,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(256, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant4",
            "name": "Rainbo Icey",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 2,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(257, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant5",
            "name": "Chocotastic Icey",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Weapon_Power": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(258, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant6",
            "name": "Blubbery Icecream",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(259, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant7",
            "name": "Lava Icey",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "LUK": 4,
                "Weapon_Power": 12
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(260, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant8",
            "name": "Legends Icey",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Weapon_Power": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(261, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant9",
            "name": "Little Wooden Katana",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(262, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant10",
            "name": "Sleek Shank",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 4,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(263, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant11",
            "name": "Carrot Horror",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 2,
                "WIS": 5,
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(264, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant12",
            "name": "Tarantulight",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(265, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant13",
            "name": "Quartz Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(266, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant14",
            "name": "Fuscismatia",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 10,
                "Defence": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(267, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant15",
            "name": "Lucky Fish Head",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(268, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant16",
            "name": "Strung Bludgeon",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(269, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant17",
            "name": "Chaotic Amarok Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 12,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(270, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant18",
            "name": "Strung Steamy",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(271, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant19",
            "name": "Cedar Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(272, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant20",
            "name": "Fishhead Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(273, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant21",
            "name": "Deathly Cluster Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(274, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant22",
            "name": "Hallowed Tail Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(275, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant23",
            "name": "Persephones Bouquet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(276, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant24",
            "name": "Chizoars Blankie",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(277, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant25",
            "name": "Chizoars Caustic Scarf",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(278, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant26",
            "name": "Polished Bludgeon",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(279, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant27",
            "name": "Skullfish Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(280, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant28",
            "name": "Crescent Moon Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Defence": 10,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(281, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant29",
            "name": "Strung Tooth of the Divine",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "AGI": 6,
                "WIS": 6,
                "LUK": 6,
                "Defence": 30,
                "Weapon_Power": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(282, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant30",
            "name": "The Divine Scarf",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 35,
                "AGI": 35,
                "WIS": 35,
                "LUK": 35,
                "Defence": 35,
                "Weapon_Power": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(283, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant31",
            "name": "Deathbloom Flower Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(284, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant32",
            "name": "Slimy Necklace",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "Defence": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(285, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant33",
            "name": "Emerald Bling Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(286, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant34",
            "name": "Charred Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(287, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant35",
            "name": "Bramble of the Emperor",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 35,
                "AGI": 35,
                "WIS": 35,
                "LUK": 35,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(288, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentPendant36",
            "name": "Butterfly Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(289, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings1",
            "name": "Gold Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(290, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings2",
            "name": "Copper Band",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(291, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings3",
            "name": "Steel Band",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 4,
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(292, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings4",
            "name": "Molden Crust",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(293, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings5",
            "name": "Toxic Bubbles Band",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "LUK": 3,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(294, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings6",
            "name": "Death Wish",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 6,
                "Weapon_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(295, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings7",
            "name": "Pugilist Demise",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(296, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings8",
            "name": "The Used Bandaid",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "AGI": 4,
                "LUK": 1,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(297, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings9",
            "name": "Chat Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "AGI": 2,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(298, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings10",
            "name": "Spikeweed Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "AGI": 2,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(299, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings11",
            "name": "Defenders Dignity",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 12
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(300, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsFishing1",
            "name": "Shallow Watering",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "AGI": 2,
                "Fishing_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(301, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsFishing2",
            "name": "Oceanic Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 9,
                "AGI": 3,
                "Fishing_Power": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(302, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsFishing3",
            "name": "Deepwater Trench Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "AGI": 4,
                "Fishing_Power": 14
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(303, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings12",
            "name": "Frisbee Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(304, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings13",
            "name": "Silver Stopwatch",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(305, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings14",
            "name": "Dooble Goopi",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1,
                "Defence": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(306, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings15",
            "name": "Sanic Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 8,
                "LUK": 4,
                "Defence": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(307, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings16",
            "name": "Efaunt Trunculus",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 10,
                "Defence": 8,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(308, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings21",
            "name": "Elf Twist Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(309, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings20",
            "name": "Rex Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "Defence": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(310, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings19",
            "name": "Bejeweled Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 7,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(311, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings22",
            "name": "Tenacity Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(312, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings18",
            "name": "The Emperor's Opal",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 30,
                "AGI": 30,
                "WIS": 30,
                "LUK": 30,
                "Defence": 8,
                "Weapon_Power": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(313, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings23",
            "name": "Neutron Ice Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 11,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(314, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings24",
            "name": "Lab Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(315, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings25",
            "name": "Chef Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(316, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings26",
            "name": "Serrated Rex Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "Defence": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(317, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings27",
            "name": "Protectors Pride",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 3,
                "Defence": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(318, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings28",
            "name": "Midnight Stopwatch",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(319, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings29",
            "name": "Dawn Stopwatch",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(320, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings30",
            "name": "Souped Lab Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(321, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings31",
            "name": "Tundra Killer Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(322, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings32",
            "name": "Nebula Killer Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 4,
                "Weapon_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(323, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings33",
            "name": "Dune Killer Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(324, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings34",
            "name": "Magma Killer Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(325, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings35",
            "name": "Zero Point Stopwatch",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Defence": 5,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(326, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings36",
            "name": "Demented Emperor Opal",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 50,
                "AGI": 50,
                "WIS": 50,
                "LUK": 50,
                "Defence": 15,
                "Weapon_Power": 12
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(327, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings37",
            "name": "Spirit Killer Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 6,
                "Weapon_Power": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(328, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRings38",
            "name": "Starstrut Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 7,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(329, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsChat1",
            "name": "Love Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(330, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsChat2",
            "name": "Leafy Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(331, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsChat3",
            "name": "Wealth Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(332, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsChat4",
            "name": "Bob Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(333, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsChat5",
            "name": "Bubble Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(334, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsChat6",
            "name": "Cthulu's Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(335, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsChat8",
            "name": "Lava Sez Buy More Gems",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(336, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsChat9",
            "name": "HONK Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(337, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsChat10",
            "name": "Meteorite Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(338, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsChat11",
            "name": "Equinox Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "AGI": 20,
                "WIS": 20,
                "LUK": 20,
                "Defence": 10,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(339, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape0",
            "name": "Angel Wings",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 5,
                "Defence": 10,
                "Weapon_Power": 5
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(340, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape1",
            "name": "Lava Wings",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 11,
                "Weapon_Power": 50
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(341, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape2",
            "name": "Easter Egg Backpack",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "Defence": 10
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(342, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape3",
            "name": "Radiant Amarok Backstabber",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 50
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(343, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape4",
            "name": "Gilded Efaunt Dislodged Tusks",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 15,
                "AGI": 15,
                "WIS": 15
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(344, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape5",
            "name": "Blighted Chizoar Shard Cape",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 3
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(345, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape6",
            "name": "Cascading Scaled Cape of Krieg",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Weapon_Power": 1
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(346, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape7",
            "name": "Molten Cloak",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 6
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(347, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape8",
            "name": "Giant Rose",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 2
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(348, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape9",
            "name": "Giant Violet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 4
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(349, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape10",
            "name": "Giant Starflower",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 6
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(350, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape11",
            "name": "Riftwalker Wings",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 30,
                "AGI": 30,
                "WIS": 30,
                "LUK": 30,
                "Defence": 60,
                "Weapon_Power": 25
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(351, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape12",
            "name": "Blooming Vine",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "AGI": 12,
                "WIS": 12,
                "LUK": 12,
                "Defence": 30,
                "Weapon_Power": 15
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(352, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape13",
            "name": "Eternal Flames of The Divine",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 11,
                "AGI": 11,
                "WIS": 11,
                "LUK": 11,
                "Defence": 25,
                "Weapon_Power": 5
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(353, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape14",
            "name": "Phoenix Wings",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 40,
                "AGI": 40,
                "WIS": 40,
                "LUK": 40,
                "Weapon_Power": 30
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(354, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape15",
            "name": "Giant Nightshade",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "Weapon_Power": 5
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(355, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape16",
            "name": "Timeless Watch",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 50,
                "AGI": 50,
                "WIS": 50,
                "LUK": 50,
                "Weapon_Power": 20
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(356, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape17",
            "name": "Gilded Emperor Wings",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 15,
                "AGI": 15,
                "WIS": 15,
                "LUK": 15,
                "Weapon_Power": 8
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(357, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape18",
            "name": "Chains of the Gilded Vaultguard",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 30,
                "Defence": 25,
                "Weapon_Power": 30
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(358, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape19",
            "name": "Dragonroll Mantlepiece",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 50,
                "Defence": 10,
                "Weapon_Power": 30
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(359, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape20",
            "name": "Beeg Egg",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 30
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(360, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape21",
            "name": "Crystal Crescent",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 30
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(361, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape22",
            "name": "Bladed Rucksack",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 50
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(362, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape23",
            "name": "Lovely Balloon",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 20
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(363, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentCape24",
            "name": "Haven Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 10
            },
            "gate": "CapevineBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(364, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWeapons2",
            "name": "Flesh Reaper",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10000,
                "AGI": 2500,
                "WIS": 1000,
                "LUK": 4200,
                "Weapon_Power": 2500
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(365, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolHyper0",
            "name": "Hyper Obol of Lucky Rolls",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(366, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolHyper1",
            "name": "Hyper Obol of Stragiwisluk",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(367, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolHyper2",
            "name": "Hyper Obol of Supa Damagio",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(368, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolHyper3",
            "name": "Hyper Obol of Destruction",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(369, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolHyperB0",
            "name": "Hyper Obol of Rare Drops",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(370, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolHyperB1",
            "name": "Hyper Obol of All Statisticals",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(371, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolHyperB2",
            "name": "Hyper Obol of Mega Damagio",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(372, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolHyperB3",
            "name": "Hyper Obol of Decimation",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(373, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronze0",
            "name": "Bronze STR Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(374, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilver0",
            "name": "Silver STR Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(375, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGold0",
            "name": "Gold STR Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(376, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinum0",
            "name": "Platinum STR Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(377, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPink0",
            "name": "Dementia STR Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 12,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(378, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronze1",
            "name": "Bronze AGI Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(379, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilver1",
            "name": "Silver AGI Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(380, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGold1",
            "name": "Gold AGI Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(381, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinum1",
            "name": "Platinum AGI Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(382, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPink1",
            "name": "Dementia AGI Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 12,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(383, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronze2",
            "name": "Bronze WIS Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(384, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilver2",
            "name": "Silver WIS Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(385, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGold2",
            "name": "Gold WIS Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(386, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinum2",
            "name": "Platinum WIS Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(387, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPink2",
            "name": "Dementia WIS Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 12,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(388, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronze3",
            "name": "Bronze LUK Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(389, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilver3",
            "name": "Silver LUK Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(390, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGold3",
            "name": "Gold LUK Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(391, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinum3",
            "name": "Platinum LUK Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(392, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPink3",
            "name": "Dementia LUK Obol",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 12,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(393, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverDamage",
            "name": "Silver Obol of Little Damage",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(394, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldDamage",
            "name": "Golden Obol of Big Boy Damage",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(395, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumDamage",
            "name": "Platinum Obol of Lethal Damage",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 2,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(396, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkDamage",
            "name": "Dementia Obol of Infinite Damage",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(397, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumSpeed",
            "name": "Platinum Obol of Blinding Speed",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(398, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronzeMining",
            "name": "Bronze Obol of Small Swings",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Mining_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(399, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverMining",
            "name": "Silver Obol of Moderate Mining",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 1,
                "Mining_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(400, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldMining",
            "name": "Golden Obol of Diligent Digging",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 2,
                "Mining_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(401, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumMining",
            "name": "Platinum Obol of Dwarven Delving",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 3,
                "Mining_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(402, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkMining",
            "name": "Dementia Obol of Magisterial Metals",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 5,
                "Mining_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(403, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronzeChoppin",
            "name": "Bronze Obol of Chippin Chops",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Choppin_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(404, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverChoppin",
            "name": "Silver Obol of Big Bark",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 1,
                "Choppin_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(405, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldChoppin",
            "name": "Golden Obol of Huge Hackin",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 2,
                "Choppin_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(406, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumChoppin",
            "name": "Platinum Obol of Lumby Loggo",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 3,
                "Choppin_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(407, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkChoppin",
            "name": "Dementia Obol of WOWOWOWWO",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 5,
                "Choppin_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(408, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronzeFishing",
            "name": "Bronze Obol of Finite Fish",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Fishing_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(409, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverFishing",
            "name": "Silver Obol of Puny Pikes",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 1,
                "Fishing_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(410, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldFishing",
            "name": "Golden Obol of Crazy Carp",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 2,
                "Fishing_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(411, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumFishing",
            "name": "Platinum Obol of Tremendous Trout",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 3,
                "Fishing_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(412, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkFishing",
            "name": "Dementia Obol of Monument Marlins",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 5,
                "Fishing_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(413, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronzeCatching",
            "name": "Bronze Obol of Few Flies",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Catching_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(414, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverCatching",
            "name": "Silver Obol of Big Bugs",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 1,
                "Catching_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(415, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldCatching",
            "name": "Golden Obol of Insane Insects",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 2,
                "Catching_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(416, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumCatching",
            "name": "Platinum Obol of Ample Anthropods",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 3,
                "Catching_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(417, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkCatching",
            "name": "Dementia Obol of Colossal Crawlies",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 5,
                "Catching_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(418, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverLuck",
            "name": "Silver Obol of Double Sixes",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(419, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldLuck",
            "name": "Golden Obol of Triple Sixes",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(420, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumLuck",
            "name": "Platinum Obol of Yahtzee Sixes",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(421, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkLuck",
            "name": "Dementia Obol of Infinisixes",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(422, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronzePop",
            "name": "Bronze Obol of Pop",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 1,
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(423, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverPop",
            "name": "Silver Obol of Pop Pop",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 3,
                "Defence": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(424, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldPop",
            "name": "Golden Obol of Poppity Pop",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 6,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(425, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumPop",
            "name": "Platinum Obol of Poppity Poppy",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 9,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(426, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkPop",
            "name": "Dementia Obol of Pop Pop Pop Pop",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 12,
                "Defence": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(427, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldKill",
            "name": "Golden Obol of Ultrakill",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(428, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumKill",
            "name": "Platinum Obol of Killimanjaro",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(429, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkKill",
            "name": "Dementia Obol of Killionaire",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(430, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverEXP",
            "name": "Silver Obol of Experience",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(431, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldEXP",
            "name": "Golden Obol of Experience",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(432, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumEXP",
            "name": "Platinum Obol of Experience",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(433, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkEXP",
            "name": "Dementia Obol of Experience",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(434, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverCard",
            "name": "Silver Obol of Cards",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(435, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldCard",
            "name": "Golden Obol of Cards",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(436, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumCard",
            "name": "Platinum Obol of Cards",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(437, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkCard",
            "name": "Dementia Obol of Cards",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(438, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronzeDef",
            "name": "Bronze Obol of Defence",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(439, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverDef",
            "name": "Silver Obol of Defence",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(440, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldDef",
            "name": "Golden Obol of Defence",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Defence": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(441, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumDef",
            "name": "Platinum Obol of Defense with an S",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Defence": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(442, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkDef",
            "name": "Dementia Obol of Defence",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Defence": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(443, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronzeTrapping",
            "name": "Bronze Obol of Trapping",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Trapping_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(444, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverTrapping",
            "name": "Silver Obol of Trapping",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 1,
                "Trapping_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(445, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldTrapping",
            "name": "Golden Obol of Trapping",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 2,
                "Trapping_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(446, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumTrapping",
            "name": "Platinum Obol of Trapping",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 3,
                "Trapping_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(447, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkTrapping",
            "name": "Dementia Obol of Trapping",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "AGI": 5,
                "Trapping_Power": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(448, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverCons",
            "name": "Silver Obol of Construction",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(449, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldCons",
            "name": "Golden Obol of Construction",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(450, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumCons",
            "name": "Platinum Obol of Construction",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(451, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkCons",
            "name": "Dementia Obol of Construction",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(452, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolBronzeWorship",
            "name": "Bronze Obol of Worship",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Worship_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(453, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSilverWorship",
            "name": "Silver Obol of Worship",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 1,
                "Worship_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(454, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolGoldWorship",
            "name": "Golden Obol of Worship",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 2,
                "Worship_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(455, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPlatinumWorship",
            "name": "Platinum Obol of Worship",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 3,
                "Worship_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(456, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolPinkWorship",
            "name": "Dementia Obol of Worship",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "WIS": 5,
                "Worship_Power": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(457, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolAmarokA",
            "name": "Granite Obol of Amarok's Stare",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 2,
                "Defence": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(458, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolEfauntA",
            "name": "Skeletal Obol of Efaunt's Gaze",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(459, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolChizoarA",
            "name": "Frozen Obol of Chizoar's Rage",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Defence": 2,
                "Weapon_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(460, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolSlush",
            "name": "Slushy Obol of Much Dilapidation",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "LUK": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(461, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolLava",
            "name": "Magma Obol of Big Time Domeo",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "LUK": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(462, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolTroll",
            "name": "Jagged Obol of Massive Trolling",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 9,
                "AGI": 9,
                "WIS": 9,
                "LUK": 9,
                "Defence": 10,
                "Weapon_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(463, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolFrog",
            "name": "Grumpy Obol of the Grandfrogger",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "Defence": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(464, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolKnight",
            "name": "Vigilant Obol of Ice Guard",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Defence": 5,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(465, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolKruk",
            "name": "Molten Obol of Dead Divine",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 15,
                "AGI": 15,
                "WIS": 15,
                "LUK": 15,
                "Weapon_Power": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(466, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "ObolEmp",
            "name": "Gilded Obol of the Emperor",
            "total": WornTotalEnum.OBOLS,
            "amounts": {
                "STR": 100,
                "AGI": 100,
                "WIS": 100,
                "LUK": 100,
                "Defence": 50,
                "Weapon_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(467, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentGown0",
            "name": "Pyromancer Robes",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1200,
                "AGI": 1200,
                "WIS": 1200,
                "LUK": 1200,
                "Defence": 3,
                "Weapon_Power": 999
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(468, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentGown1",
            "name": "Cobalt Robe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Defence": 30,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(469, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentGown2",
            "name": "Abyssal Robe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 7,
                "AGI": 7,
                "WIS": 7,
                "LUK": 7,
                "Defence": 40,
                "Weapon_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(470, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentGown3",
            "name": "Evergreen Robe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 8,
                "AGI": 8,
                "WIS": 8,
                "LUK": 8,
                "Defence": 40,
                "Weapon_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(471, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentGown4",
            "name": "Silkshard Robe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 10,
                "Weapon_Power": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(472, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentGown5",
            "name": "Corsair Uniform",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "AGI": 6,
                "WIS": 6,
                "LUK": 6,
                "Defence": 25,
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(473, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentGown6",
            "name": "Bulwark Armor",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Defence": 50,
                "Weapon_Power": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(474, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentGown7",
            "name": "Time Traveler Outfit",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Defence": 50,
                "Weapon_Power": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(475, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentGown8",
            "name": "Arctic Furcoat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "AGI": 20,
                "WIS": 20,
                "LUK": 20,
                "Defence": 30,
                "Weapon_Power": 35
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(476, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentGown9",
            "name": "Celebration Gown",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 15,
                "AGI": 15,
                "WIS": 15,
                "LUK": 20,
                "Defence": 20,
                "Weapon_Power": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(477, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain0",
            "name": "Simple Key Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(478, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain1",
            "name": "Leafy Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(479, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain2",
            "name": "Red Sneaker Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(480, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain3",
            "name": "Wartooth Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(481, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain4",
            "name": "8 Ball Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(482, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain5",
            "name": "Piggy Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(483, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain6",
            "name": "Dumbphone Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(484, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain7",
            "name": "Horn Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(485, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain8",
            "name": "Rustic Key Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(486, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain9",
            "name": "Taco Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(487, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain10",
            "name": "Cactus Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(488, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain11",
            "name": "Relic Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(489, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain12",
            "name": "Balloon Dog Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(490, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain13",
            "name": "Frozen Tart Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(491, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain14",
            "name": "Whatamelon Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(492, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain15",
            "name": "9 Ball Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(493, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain16",
            "name": "Pincer Hand Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(494, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain17",
            "name": "Gilded Key Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(495, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain18",
            "name": "Sushi Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(496, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain19",
            "name": "Time Candy Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(497, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain20",
            "name": "Star Blobulyte Galaxy Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(498, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain21",
            "name": "Mmm Donut Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(499, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain22",
            "name": "Negative 7 Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(500, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain23",
            "name": "Diamond Honker Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(501, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain24",
            "name": "BobGoldPickle Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(502, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain25",
            "name": "Eye Owe Ess Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(503, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain26",
            "name": "Key to Desert Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(504, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain27",
            "name": "Key to Mountains Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(505, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain28",
            "name": "Key to Purgatory Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(506, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentKeychain29",
            "name": "Spiritlord Horn Chain",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(507, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools1",
            "name": "Junk Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "Mining_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(508, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools2",
            "name": "Copper Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "Mining_Power": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(509, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools3",
            "name": "Iron Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 2,
                "Mining_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(510, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools5",
            "name": "Gold Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 8,
                "AGI": 3,
                "Mining_Power": 13
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(511, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools6",
            "name": "Platinum Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 11,
                "AGI": 4,
                "Mining_Power": 16
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(512, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools7",
            "name": "Dementia Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 15,
                "AGI": 5,
                "Mining_Power": 19
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(513, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools11",
            "name": "Void Imperium Pik",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 18,
                "AGI": 6,
                "Mining_Power": 24
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(514, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools8",
            "name": "Lustre Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 25,
                "AGI": 10,
                "Defence": 7,
                "Mining_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(515, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools12",
            "name": "Starfire Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 30,
                "AGI": 12,
                "Defence": 15,
                "Mining_Power": 35
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(516, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools9",
            "name": "Dreadlo Pickolo",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 35,
                "AGI": 15,
                "Defence": 25,
                "Mining_Power": 42
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(517, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools14",
            "name": "Marbiglass Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 42,
                "AGI": 20,
                "Defence": 30,
                "Mining_Power": 51
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(518, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools15",
            "name": "Destroyer of the Mollo Gomme",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 55,
                "AGI": 25,
                "Defence": 35,
                "Mining_Power": 62
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(519, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools16",
            "name": "Prehistoric Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 80,
                "AGI": 30,
                "Defence": 45,
                "Mining_Power": 75
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(520, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools17",
            "name": "Brimstone Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 100,
                "AGI": 40,
                "Defence": 50,
                "Mining_Power": 90
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(521, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools10",
            "name": "Poopy Pickaxe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 3,
                "Mining_Power": 18
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(522, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentTools13",
            "name": "Skewered Snek",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 12,
                "Mining_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(523, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet0",
            "name": "Old Hatchet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 1,
                "Choppin_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(524, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet3",
            "name": "Copper Chopper",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 1,
                "WIS": 3,
                "Choppin_Power": 7
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(525, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet1",
            "name": "Iron Hatchet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "WIS": 5,
                "Choppin_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(526, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet2b",
            "name": "Stinky Axe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 8,
                "LUK": 4,
                "Choppin_Power": 18
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(527, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet2",
            "name": "Golden Axe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 8,
                "LUK": 4,
                "Choppin_Power": 14
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(528, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet4",
            "name": "Plat Hatchet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 5,
                "WIS": 14,
                "Choppin_Power": 18
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(529, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet5",
            "name": "Dementia Dicer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 6,
                "WIS": 17,
                "Choppin_Power": 23
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(530, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet7",
            "name": "Void Imperium Axe",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 7,
                "WIS": 20,
                "Choppin_Power": 26
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(531, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet6",
            "name": "Lustre Logger",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 24,
                "LUK": 8,
                "Choppin_Power": 29
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(532, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet8",
            "name": "Starfire Hatchet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 9,
                "WIS": 28,
                "LUK": 3,
                "Choppin_Power": 35
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(533, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet9",
            "name": "Dreadlo Hatchet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 32,
                "LUK": 4,
                "Choppin_Power": 40
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(534, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet12",
            "name": "Marbiglass Hatchet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 40,
                "LUK": 5,
                "Choppin_Power": 50
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(535, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet10",
            "name": "Annihilator of the Yggdrasil",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 8,
                "AGI": 8,
                "WIS": 50,
                "LUK": 8,
                "Choppin_Power": 62
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(536, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet11",
            "name": "Grumbie the Hatchet Hammer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "Choppin_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(537, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet13",
            "name": "Prehistoric Choppah",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 100,
                "Choppin_Power": 75
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(538, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentToolsHatchet14",
            "name": "Brimstone Choppah",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 120,
                "Choppin_Power": 90
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(539, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod1",
            "name": "Wood Fishing Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "Fishing_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(540, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod2",
            "name": "Copper Fish Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "Fishing_Power": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(541, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod3",
            "name": "Iron Fishing Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "WIS": 1,
                "Fishing_Power": 13
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(542, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod4",
            "name": "Gold Fishing Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "LUK": 4,
                "Fishing_Power": 19
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(543, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod5",
            "name": "Plat Fishing Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 9,
                "Fishing_Power": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(544, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod6",
            "name": "Dementia Rod for Fishing",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "Fishing_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(545, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod7",
            "name": "Void Imperium Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 15,
                "Fishing_Power": 36
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(546, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod8",
            "name": "Lustre Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "Fishing_Power": 43
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(547, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod9",
            "name": "Starfire Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 25,
                "Fishing_Power": 50
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(548, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod10",
            "name": "Dreadlo Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 35,
                "Fishing_Power": 60
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(549, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod11",
            "name": "Marbiglass Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 50,
                "Fishing_Power": 72
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(550, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod12",
            "name": "Angler of the Iliunne",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 75,
                "Fishing_Power": 85
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(551, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod13",
            "name": "Prehistoric Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 100,
                "Fishing_Power": 110
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(552, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "FishingRod14",
            "name": "Brimstone Rod",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 125,
                "Fishing_Power": 140
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(553, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet1",
            "name": "Bug Net",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 2,
                "Catching_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(554, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet2",
            "name": "Copper Netted Net",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 3,
                "Catching_Power": 9
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(555, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet3",
            "name": "Reinforced Net",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 4,
                "Catching_Power": 14
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(556, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet4",
            "name": "Golden Net",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 6,
                "Catching_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(557, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet5",
            "name": "Platinet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 7,
                "Catching_Power": 26
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(558, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet6",
            "name": "Dementia Net",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 9,
                "Catching_Power": 31
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(559, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet7",
            "name": "Void Imperium Net",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "AGI": 12,
                "Catching_Power": 37
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(560, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet8",
            "name": "Lustre Netting",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 8,
                "AGI": 15,
                "Catching_Power": 45
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(561, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet9",
            "name": "Starfire Trim Netting",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 20,
                "Catching_Power": 55
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(562, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet10",
            "name": "Dreadlo Matted Netting",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 13,
                "AGI": 25,
                "Catching_Power": 65
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(563, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet11",
            "name": "Marbiglass Netting",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 15,
                "AGI": 32,
                "Catching_Power": 78
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(564, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet12",
            "name": "Wrangler of the Qoxzul",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "AGI": 45,
                "Catching_Power": 92
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(565, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet13",
            "name": "Prehistoric Netting",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 25,
                "AGI": 70,
                "Catching_Power": 110
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(566, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "CatchingNet14",
            "name": "Brimstone Netting",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 25,
                "AGI": 70,
                "Catching_Power": 110
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(567, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet1",
            "name": "Cardboard Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 2,
                "Trapping_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(568, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet2",
            "name": "Silkskin Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 4,
                "Trapping_Power": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(569, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet3",
            "name": "Wooden Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 7,
                "Trapping_Power": 13
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(570, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet4",
            "name": "Natural Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 10,
                "Trapping_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(571, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet5",
            "name": "Steel Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 12,
                "Trapping_Power": 26
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(572, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet6",
            "name": "Meaty Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 15,
                "Trapping_Power": 34
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(573, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet7",
            "name": "Royal Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 20,
                "Trapping_Power": 45
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(574, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet8",
            "name": "Egalitarian Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 38,
                "Trapping_Power": 55
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(575, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet9",
            "name": "Forbidden Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 56,
                "Trapping_Power": 67
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(576, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet10",
            "name": "Containment of the Zrgyios",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 80,
                "Trapping_Power": 80
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(577, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet11",
            "name": "Prehistoric Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 100,
                "Trapping_Power": 110
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(578, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "TrapBoxSet12",
            "name": "Brimstone Traps",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 150,
                "Trapping_Power": 140
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(579, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull1",
            "name": "Wax Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 2,
                "Worship_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(580, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull2",
            "name": "Ceramic Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 4,
                "Worship_Power": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(581, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull3",
            "name": "Horned Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 7,
                "Worship_Power": 13
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(582, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull4",
            "name": "Prickle Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 10,
                "Worship_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(583, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull5",
            "name": "Manifested Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 12,
                "Worship_Power": 26
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(584, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull6",
            "name": "Glauss Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 15,
                "Worship_Power": 34
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(585, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull7",
            "name": "Luciferian Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 20,
                "Worship_Power": 45
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(586, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull8",
            "name": "Slush Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 25,
                "Worship_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(587, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull9",
            "name": "Dreadnaught Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Worship_Power": 55
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(588, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull10",
            "name": "Cultist Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Worship_Power": 63
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(589, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull11",
            "name": "Crystal Skull of Esquire Vnoze",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Worship_Power": 70
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(590, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull12",
            "name": "Prehistoric Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Worship_Power": 90
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(591, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "WorshipSkull13",
            "name": "Brimstone Skull",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Worship_Power": 115
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(592, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DNAgun0",
            "name": "Sappy DNA Splicer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 10,
                "Dung_Power": 50
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(593, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DNAgun1",
            "name": "Bolstered DNA Splicer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Defence": 15,
                "Dung_Power": 70
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(594, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DNAgun2",
            "name": "Double Barreled DNA Splicer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 15,
                "AGI": 15,
                "WIS": 15,
                "LUK": 15,
                "Defence": 23,
                "Dung_Power": 100
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(595, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DNAgun3",
            "name": "Ergonomic DNA Splicer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "AGI": 20,
                "WIS": 20,
                "LUK": 20,
                "Defence": 35,
                "Dung_Power": 150
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(596, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentWandsArc0",
            "name": "Arcanist Staff",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(597, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBowsTempest0",
            "name": "Tempest Bow of Dust",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(598, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBowsTempest1",
            "name": "Tempest Bow of Ice",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(599, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBowsTempest2",
            "name": "Tempest Bow of Fire",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(600, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBowsTempest3",
            "name": "Tempest Bow of Wind",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(601, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentBowsTempest4",
            "name": "Tempest Bow of Grass",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(602, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsTempest4",
            "name": "Tempest Ring of Power",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(603, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentRingsTempest7",
            "name": "Tempest Ring of Death",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(604, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchA1",
            "name": "Boxing Gloves I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 4
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(605, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchA2",
            "name": "Boxing Gloves II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 5
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(606, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchA3",
            "name": "Boxing Gloves III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 6
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(607, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchA4",
            "name": "Boxing Gloves IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 7
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(608, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchA5",
            "name": "Boxing Gloves V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 8
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(609, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchB1",
            "name": "The Stingers I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 9
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(610, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchB2",
            "name": "The Stingers II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 10
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(611, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchB3",
            "name": "The Stingers III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 11
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(612, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchB4",
            "name": "The Stingers IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 12
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(613, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchB5",
            "name": "The Stingers V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 13
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(614, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchC1",
            "name": "Bandage Wraps I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 14
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(615, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchC2",
            "name": "Bandage Wraps II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 15
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(616, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchC3",
            "name": "Bandage Wraps III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 17
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(617, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchC4",
            "name": "Bandage Wraps IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 18
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(618, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchC5",
            "name": "Bandage Wraps V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 20
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(619, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchD1",
            "name": "Uninflated Glove I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 22
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(620, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchD2",
            "name": "Uninflated Glove II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 24
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(621, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchD3",
            "name": "Uninflated Glove III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 26
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(622, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchD4",
            "name": "Uninflated Glove IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 28
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(623, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchD5",
            "name": "Uninflated Glove V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 30
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(624, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchE1",
            "name": "Eclectic Ordeal I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 32
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(625, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchE2",
            "name": "Eclectic Ordeal II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 34
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(626, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchE3",
            "name": "Eclectic Ordeal III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 36
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(627, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchE4",
            "name": "Eclectic Ordeal IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 38
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(628, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchE5",
            "name": "Eclectic Ordeal V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 40
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(629, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchF1",
            "name": "Knuckle Sabres I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 42
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(630, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchF2",
            "name": "Knuckle Sabres II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 44
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(631, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchF3",
            "name": "Knuckle Sabres III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 46
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(632, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchF4",
            "name": "Knuckle Sabres IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 48
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(633, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponPunchF5",
            "name": "Knuckle Sabres V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 50
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(634, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordA1",
            "name": "Wooden Spear I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 4
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(635, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordA2",
            "name": "Wooden Spear II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 5
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(636, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordA3",
            "name": "Wooden Spear III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 6
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(637, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordA4",
            "name": "Wooden Spear IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 7
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(638, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordA5",
            "name": "Wooden Spear V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 8
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(639, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordB1",
            "name": "Steel Axe I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 9
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(640, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordB2",
            "name": "Steel Axe II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 10
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(641, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordB3",
            "name": "Steel Axe III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 11
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(642, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordB4",
            "name": "Steel Axe IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 12
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(643, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordB5",
            "name": "Steel Axe V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 13
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(644, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordC1",
            "name": "Royal Bayonet I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 14
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(645, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordC2",
            "name": "Royal Bayonet II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 15
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(646, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordC3",
            "name": "Royal Bayonet III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 17
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(647, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordC4",
            "name": "Royal Bayonet IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 18
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(648, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordC5",
            "name": "Royal Bayonet V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 20
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(649, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordD1",
            "name": "Enforced Slasher I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 22
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(650, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordD2",
            "name": "Enforced Slasher II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 24
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(651, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordD3",
            "name": "Enforced Slasher III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 26
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(652, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordD4",
            "name": "Enforced Slasher IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 28
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(653, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordD5",
            "name": "Enforced Slasher V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 30
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(654, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordE1",
            "name": "The Ice Breaker I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 32
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(655, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordE2",
            "name": "The Ice Breaker II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 34
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(656, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordE3",
            "name": "The Ice Breaker III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 36
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(657, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordE4",
            "name": "The Ice Breaker IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 38
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(658, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordE5",
            "name": "The Ice Breaker V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 40
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(659, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordF1",
            "name": "Deuscythe I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 42
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(660, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordF2",
            "name": "Deuscythe II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 44
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(661, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordF3",
            "name": "Deuscythe III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 46
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(662, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordF4",
            "name": "Deuscythe IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 48
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(663, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSwordF5",
            "name": "Deuscythe V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 50
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(664, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowA1",
            "name": "Wooden Bow I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 4
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(665, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowA2",
            "name": "Wooden Bow II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 5
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(666, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowA3",
            "name": "Wooden Bow III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 6
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(667, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowA4",
            "name": "Wooden Bow IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 7
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(668, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowA5",
            "name": "Wooden Bow V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 8
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(669, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowB1",
            "name": "Birch Longbow I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 9
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(670, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowB2",
            "name": "Birch Longbow II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 10
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(671, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowB3",
            "name": "Birch Longbow III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 11
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(672, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowB4",
            "name": "Birch Longbow IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 12
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(673, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowB5",
            "name": "Birch Longbow V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 13
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(674, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowC1",
            "name": "Spiked Menace I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 14
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(675, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowC2",
            "name": "Spiked Menace II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 15
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(676, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowC3",
            "name": "Spiked Menace III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 17
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(677, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowC4",
            "name": "Spiked Menace IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 18
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(678, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowC5",
            "name": "Spiked Menace V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 20
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(679, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowD1",
            "name": "Pharoah Bow I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 22
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(680, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowD2",
            "name": "Pharoah Bow II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 24
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(681, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowD3",
            "name": "Pharoah Bow III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 26
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(682, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowD4",
            "name": "Pharoah Bow IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 28
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(683, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowD5",
            "name": "Pharoah Bow V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 30
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(684, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowE1",
            "name": "Blizzard Bow I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 32
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(685, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowE2",
            "name": "Blizzard Bow II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 34
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(686, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowE3",
            "name": "Blizzard Bow III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 36
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(687, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowE4",
            "name": "Blizzard Bow IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 38
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(688, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowE5",
            "name": "Blizzard Bow V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 40
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(689, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowF1",
            "name": "Blackhole Bow I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 42
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(690, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowF2",
            "name": "Blackhole Bow II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 44
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(691, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowF3",
            "name": "Blackhole Bow III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 46
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(692, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowF4",
            "name": "Blackhole Bow IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 48
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(693, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBowF5",
            "name": "Blackhole Bow V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 50
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(694, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandA1",
            "name": "Gnarled Wand I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 4
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(695, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandA2",
            "name": "Gnarled Wand II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 5
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(696, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandA3",
            "name": "Gnarled Wand III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 6
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(697, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandA4",
            "name": "Gnarled Wand IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 7
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(698, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandA5",
            "name": "Gnarled Wand V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 8
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(699, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandB1",
            "name": "Quarterstaff I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 9
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(700, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandB2",
            "name": "Quarterstaff II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 10
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(701, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandB3",
            "name": "Quarterstaff III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 11
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(702, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandB4",
            "name": "Quarterstaff IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 12
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(703, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandB5",
            "name": "Quarterstaff V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 13
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(704, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandC1",
            "name": "Starlight I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 14
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(705, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandC2",
            "name": "Starlight II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 15
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(706, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandC3",
            "name": "Starlight III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 17
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(707, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandC4",
            "name": "Starlight IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 18
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(708, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandC5",
            "name": "Starlight V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 20
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(709, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandD1",
            "name": "Crows Nest I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 22
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(710, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandD2",
            "name": "Crows Nest II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 24
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(711, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandD3",
            "name": "Crows Nest III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 26
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(712, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandD4",
            "name": "Crows Nest IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 28
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(713, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandD5",
            "name": "Crows Nest V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 30
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(714, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandE1",
            "name": "Spriggly Storm I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 32
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(715, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandE2",
            "name": "Spriggly Storm II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 34
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(716, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandE3",
            "name": "Spriggly Storm III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 36
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(717, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandE4",
            "name": "Spriggly Storm IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 38
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(718, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandE5",
            "name": "Spriggly Storm V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 40
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(719, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandF1",
            "name": "Grey Gatsby I",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 42
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(720, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandF2",
            "name": "Grey Gatsby II",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 44
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(721, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandF3",
            "name": "Grey Gatsby III",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 46
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(722, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandF4",
            "name": "Grey Gatsby IV",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 48
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(723, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWandF5",
            "name": "Grey Gatsby V",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 50
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(724, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponSword1",
            "name": "Wooden Spear",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 7
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(725, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponWand1",
            "name": "Wooden Spear",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 7
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(726, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungWeaponBow1",
            "name": "Wooden Spear",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Dung_Power": 7
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(727, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentHats0",
            "name": "Field Brim",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(728, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentHats1",
            "name": "Grassy Brim",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(729, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentHats2",
            "name": "Winter Brim",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(730, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentHats3",
            "name": "Maize Brim",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(731, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentHats4",
            "name": "The Crow Perch",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(732, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentShirt0",
            "name": "White Tee",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 1,
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(733, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentShirt1",
            "name": "Green Shirt",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 2,
                "Defence": 2
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(734, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentShirt2",
            "name": "Blue Stripe Tee",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 4,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(735, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentShirt3",
            "name": "Purple Diagonal Striped Shirt",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 8,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(736, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentShirt4",
            "name": "Solar Shirt",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 15,
                "Defence": 6
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(737, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentPants0",
            "name": "Boring Jeans",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "Defence": 1
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(738, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentPants1",
            "name": "Camo Jeans",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "Defence": 2
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(739, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentPants2",
            "name": "Sandblasted Jeans",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "Defence": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(740, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentPants3",
            "name": "Royale Jeans",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "Defence": 4
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(741, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentPants4",
            "name": "Pop Lock and Drop Jeans",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "Defence": 6
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(742, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentShoes0",
            "name": "Dull Flops",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(743, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentShoes1",
            "name": "Flap Flops",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(744, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentShoes2",
            "name": "Floop Floops",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(745, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentShoes3",
            "name": "Fluppo Wuppos",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(746, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentShoes4",
            "name": "Flipper Snapper Slipper Floppers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 3
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(747, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentPendant0",
            "name": "Quartz Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 5
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(748, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentPendant1",
            "name": "Shruck Stone Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 5
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(749, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentPendant2",
            "name": "Skydive Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 5
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(750, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentPendant3",
            "name": "Maegatia Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 5
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(751, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentPendant4",
            "name": "Lava Diamond Double Pendant",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 5
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(752, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentRings0",
            "name": "Silver Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(753, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentRings1",
            "name": "Booger Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(754, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentRings2",
            "name": "Cold Fusion Rock Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(755, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentRings3",
            "name": "Creeper Peeper Ring",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(756, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "DungEquipmentRings4",
            "name": "Jewels of the Setting Sun",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 2
            },
            "gate": undefined,
            "inDungeon": true
        }),
        new WornItemBase(757, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy1",
            "name": "King of Food",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Defence": 25,
                "Weapon_Power": 3
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(758, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy2",
            "name": "Lucky Lad",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 7
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(759, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy3",
            "name": "Club Member",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 5,
                "Defence": 5
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(760, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy4",
            "name": "I Made This Game",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(761, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy5",
            "name": "Dice Dynamo",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 5,
                "Weapon_Power": 1
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(762, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy6",
            "name": "Blunder Hero",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 15,
                "Weapon_Power": 2
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(763, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy7",
            "name": "Original Gamer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "LUK": 2
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(764, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy8",
            "name": "Trailblazer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Weapon_Power": 4
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(765, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy9",
            "name": "Ultra Unboxer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Defence": 3
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(766, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy10",
            "name": "Critter Baron",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 20
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(767, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy11",
            "name": "YumYum Sheriff",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 8,
                "AGI": 8,
                "WIS": 8,
                "LUK": 8,
                "Defence": 25,
                "Weapon_Power": 2
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(768, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy12",
            "name": "Megalodon",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 15,
                "Defence": 30,
                "Weapon_Power": 5
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(769, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy13",
            "name": "Club Maestro",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 20,
                "Defence": 20,
                "Weapon_Power": 1
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(770, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy14",
            "name": "Beach Bro",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Weapon_Power": 2
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(771, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy15",
            "name": "Frost Prince",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Defence": 50,
                "Weapon_Power": 2
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(772, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy16",
            "name": "Idle Skiller",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "AGI": 20,
                "WIS": 20,
                "LUK": 20,
                "Weapon_Power": 3
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(773, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy17",
            "name": "One of the Divine",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 30,
                "AGI": 30,
                "WIS": 30,
                "LUK": 30,
                "Weapon_Power": 10
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(774, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy18",
            "name": "Master of Nothing",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 26,
                "AGI": 26,
                "WIS": 26,
                "LUK": 26,
                "Weapon_Power": 5
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(775, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy19",
            "name": "Nebula Royal",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(776, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy20",
            "name": "Luckier Lad",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 50
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(777, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy21",
            "name": "Baller",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Defence": 3,
                "Weapon_Power": 3
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(778, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy22",
            "name": "Gladiator",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(779, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy23",
            "name": "Heroic Spirit",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Defence": 50,
                "Weapon_Power": 5
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(780, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy24",
            "name": "Nine Dart Finish",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 50,
                "Weapon_Power": 9
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(781, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "Trophy25",
            "name": "Luckiest Lad",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 50
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(782, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag1",
            "name": "Riftwalker Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 8,
                "AGI": 8,
                "WIS": 8,
                "LUK": 8,
                "Weapon_Power": 6
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(783, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag2",
            "name": "Lava's Awesome Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 200,
                "AGI": 200,
                "WIS": 200,
                "LUK": 200,
                "Defence": 3,
                "Weapon_Power": 100
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(784, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag3",
            "name": "Balling Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 40,
                "Defence": 20
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(785, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag4",
            "name": "Vman Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 30,
                "Weapon_Power": 1
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(786, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag5",
            "name": "Spring Flowers Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "LUK": 4
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(787, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag6b",
            "name": "Trash Tuna Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 30
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(788, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag7",
            "name": "Island Adventurer Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 12,
                "AGI": 12,
                "WIS": 12,
                "LUK": 12,
                "Weapon_Power": 12
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(789, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag8",
            "name": "Summer Shovel Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "LUK": 4,
                "Weapon_Power": 4
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(790, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag9",
            "name": "Falloween Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(791, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag10",
            "name": "3rd Anniversary IdleOn Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Defence": 3,
                "Weapon_Power": 3
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(792, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag11",
            "name": "Nightshade Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 1,
                "Weapon_Power": 2
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(793, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag12",
            "name": "Megafeather Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Weapon_Power": 5
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(794, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag13",
            "name": "Timeless Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Weapon_Power": 5
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(795, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag14",
            "name": "Snowflake Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 2
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(796, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag15",
            "name": "Frostyman Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 6,
                "AGI": 6,
                "WIS": 6,
                "LUK": 6,
                "Defence": 25,
                "Weapon_Power": 5
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(797, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag16",
            "name": "Lovely Day Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 8,
                "AGI": 8,
                "WIS": 8,
                "Defence": 25,
                "Weapon_Power": 10
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(798, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag17",
            "name": "Spectacular 4th Year Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "LUK": 4,
                "Defence": 44,
                "Weapon_Power": 4
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(799, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag18",
            "name": "4th Anniversary IdleOn Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "LUK": 4,
                "Defence": 4
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(800, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag19",
            "name": "Aethermoon Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 20,
                "AGI": 20,
                "WIS": 20,
                "Defence": 30,
                "Weapon_Power": 10
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(801, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag20",
            "name": "Deadbones Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 10,
                "Defence": 15,
                "Weapon_Power": 7
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(802, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag21",
            "name": "Treasure Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 10,
                "Defence": 15,
                "Weapon_Power": 7
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(803, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag22",
            "name": "Tome Apprentice Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(804, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag23",
            "name": "Tome Journeyman Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 2
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(805, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag24",
            "name": "Tome Expert Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 2
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(806, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag25",
            "name": "Tome Elite Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 3
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(807, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag26",
            "name": "Tome Pro Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 4
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(808, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag27",
            "name": "Tome Master Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 5
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(809, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag28",
            "name": "Tome Legend Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 10
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(810, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag29",
            "name": "Reliquarium Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(811, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag30",
            "name": "Cropfall Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 10
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(812, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag35",
            "name": "5th Anniversary IdleOn Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 5
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(813, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag36",
            "name": "Wonderful 5th Year Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 55,
                "Weapon_Power": 5
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(814, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag37",
            "name": "Grand Egg Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 40,
                "AGI": 40,
                "WIS": 40,
                "LUK": 40,
                "Defence": 70,
                "Weapon_Power": 20
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(815, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag41",
            "name": "All That Glitters Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 50
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(816, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag42",
            "name": "Singed Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(817, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentNametag44",
            "name": "Spooky Scary Nametag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "Weapon_Power": 1
            },
            "gate": "GalleryBonusSystemON",
            "inDungeon": false
        }),
        new WornItemBase(818, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats31",
            "name": "Smitty's Bubble Blowing Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(819, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats32",
            "name": "Bandit Bob Mask",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(820, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats33",
            "name": "Paper Bag",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(821, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats34",
            "name": "Parasite",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(822, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats35",
            "name": "Diamond Horns",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(823, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats36",
            "name": "Halloween Pumpkin",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(824, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats40",
            "name": "Pardoned Turkey",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(825, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats37",
            "name": "Hotdog Hero",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(826, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats38",
            "name": "Invisible Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(827, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats46",
            "name": "Strawbiggy",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(828, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats47",
            "name": "Pop Cat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(829, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats48",
            "name": "Dairy Dunk",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(830, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats49",
            "name": "The Classic",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(831, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats50",
            "name": "Green Beanie",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(832, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats43",
            "name": "Snowman",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(833, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats45",
            "name": "Giftmas Tree",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(834, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats57",
            "name": "Big Bunny",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(835, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats62",
            "name": "Fluffy Ramsy",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(836, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats65",
            "name": "The Red Boaty",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 2
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(837, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats69",
            "name": "Giftmas Snoozy Cap",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(838, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats80",
            "name": "Corgi Topper",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(839, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats109",
            "name": "Husky Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(840, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats81",
            "name": "Siege Captain Cap",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(841, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats82",
            "name": "Ele Sorcerer Pointed Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(842, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats85",
            "name": "Bedsheet with Holes",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(843, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats86",
            "name": "Carrotman Mask",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(844, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats87",
            "name": "Glublin Mask",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(845, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats88",
            "name": "Bloque Mask",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(846, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats89",
            "name": "Borzoi Topper",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(847, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats90",
            "name": "Straw Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(848, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats91",
            "name": "Wig Bandana",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(849, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats92",
            "name": "Funky Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(850, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats93",
            "name": "Reinforced Headband",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(851, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats94",
            "name": "Shogun Helmet",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(852, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats95",
            "name": "Gilded Headband",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(853, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats96",
            "name": "Bamboo Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(854, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats97",
            "name": "Festive Beast Mask",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(855, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats98",
            "name": "Heiress Headdress",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(856, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats99",
            "name": "Spirited Mane",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(857, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats100",
            "name": "Fiery Mane",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(858, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats101",
            "name": "Guardian Mane",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(859, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats102",
            "name": "Fanned Blossomage",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(860, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats103",
            "name": "Dainty Brim",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(861, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats104",
            "name": "Charcoal Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(862, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats110",
            "name": "Yellow Beanie",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(863, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats112",
            "name": "Deathbringer Hood of Death",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(864, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats113",
            "name": "Pink Beanie",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(865, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats114",
            "name": "True Crown",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(866, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats115",
            "name": "Celebration Mane",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(867, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats116",
            "name": "Goldberry",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(868, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats117",
            "name": "Orange Beanie",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(869, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats118",
            "name": "Windwalker Hood",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(870, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats120",
            "name": "Umbrella Brim",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(871, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats121",
            "name": "Bloo Creamer",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(872, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats122",
            "name": "Arcanist Crown",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(873, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats124",
            "name": "Alpine Beanie",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(874, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats125",
            "name": "Rudolph Antlers",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(875, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats126",
            "name": "Helper Elf Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(876, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats127",
            "name": "Seal Team Skipper Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(877, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats128",
            "name": "Lovely Top Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(878, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats129",
            "name": "Polkadot Beanie",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "AGI": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(879, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats131",
            "name": "Lucky Ducky Brim",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(880, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats132",
            "name": "Time Traveler Top Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(881, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats133",
            "name": "Native Headdress",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(882, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats134",
            "name": "Starry Hairpins",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(883, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats135",
            "name": "Blonde Hairpiece",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(884, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats140",
            "name": "Legion Commander Bicorne",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(885, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats141",
            "name": "Fudd Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(886, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats145",
            "name": "Witch Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(887, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats146",
            "name": "Stiltmole Mask",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(888, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats147",
            "name": "Warlock Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "WIS": 5
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(889, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats152",
            "name": "Diggy Diggy Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "STR": 5
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(890, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats136",
            "name": "Bronze Tournament Spike Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(891, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats137",
            "name": "Silver Tournament Spike Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(892, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats138",
            "name": "Gold Tournament Spike Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(893, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats142",
            "name": "Bronze Tournament Wrapped Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(894, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats143",
            "name": "Silver Tournament Wrapped Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(895, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats144",
            "name": "Gold Tournament Wrapped Hat",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(896, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats148",
            "name": "Bronze Tournament Conehead",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(897, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats149",
            "name": "Silver Tournament Conehead",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(898, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats150",
            "name": "Gold Tournament Conehead",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(899, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats154",
            "name": "Bronze Tournament Honker",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(900, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats155",
            "name": "Silver Tournament Honker",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(901, <WornItemModel>{
            "repository": "ItemRepo",
            "key": "EquipmentHats156",
            "name": "Gold Tournament Honker",
            "total": WornTotalEnum.WORN,
            "amounts": {
                "LUK": 1
            },
            "gate": "PremHatBonusesSystemON",
            "inDungeon": false
        }),
        new WornItemBase(902, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHatsBeg1",
            "name": "Ice Cream Sundae",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "LUK": 10,
                "Defence": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(903, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats10",
            "name": "Pink Headband",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 4,
                "AGI": 4,
                "WIS": 4,
                "LUK": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(904, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats84",
            "name": "The Crow Perch",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "Defence": 1,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(905, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats21",
            "name": "Birthday Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "LUK": 5,
                "Defence": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(906, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats107",
            "name": "Shiny Bored Beanie",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "Defence": 100,
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(907, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats42",
            "name": "Santa Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(908, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats111",
            "name": "Epic Santa Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 3,
                "AGI": 3,
                "WIS": 3,
                "LUK": 3,
                "Defence": 15,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(909, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats51",
            "name": "Big Pretty Bow",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(910, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats55",
            "name": "Steam Cap",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(911, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats108",
            "name": "3rd Anniversary Ice Cream Topper",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(912, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats56",
            "name": "Bunny Ears",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "AGI": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(913, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats63",
            "name": "Summer Shell",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "AGI": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(914, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats64",
            "name": "Nuget Cake Fedora",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "LUK": 10,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(915, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats66",
            "name": "Honker Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "Defence": 60,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(916, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats67",
            "name": "Acorn Topper",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "Defence": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(917, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats75",
            "name": "Apple Launch Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "Defence": 3,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(918, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats76",
            "name": "Funny Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 10,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(919, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats78",
            "name": "Meteorhead",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 5,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(920, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats79",
            "name": "Ice Guard Helmet",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "LUK": 5,
                "Defence": 5,
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(921, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats31",
            "name": "Smitty's Bubble Blowing Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(922, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats32",
            "name": "Bandit Bob Mask",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(923, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats33",
            "name": "Paper Bag",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(924, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats34",
            "name": "Parasite",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(925, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats35",
            "name": "Diamond Horns",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(926, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats36",
            "name": "Halloween Pumpkin",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(927, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats40",
            "name": "Pardoned Turkey",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(928, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats37",
            "name": "Hotdog Hero",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(929, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats38",
            "name": "Invisible Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(930, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats46",
            "name": "Strawbiggy",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(931, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats47",
            "name": "Pop Cat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(932, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats48",
            "name": "Dairy Dunk",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(933, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats49",
            "name": "The Classic",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(934, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats50",
            "name": "Green Beanie",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(935, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats43",
            "name": "Snowman",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(936, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats45",
            "name": "Giftmas Tree",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(937, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats57",
            "name": "Big Bunny",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(938, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats62",
            "name": "Fluffy Ramsy",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(939, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats65",
            "name": "The Red Boaty",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(940, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats69",
            "name": "Giftmas Snoozy Cap",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(941, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats80",
            "name": "Corgi Topper",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(942, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats109",
            "name": "Husky Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(943, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats81",
            "name": "Siege Captain Cap",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(944, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats82",
            "name": "Ele Sorcerer Pointed Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(945, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats85",
            "name": "Bedsheet with Holes",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(946, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats86",
            "name": "Carrotman Mask",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(947, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats87",
            "name": "Glublin Mask",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(948, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats88",
            "name": "Bloque Mask",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(949, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats89",
            "name": "Borzoi Topper",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(950, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats90",
            "name": "Straw Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(951, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats91",
            "name": "Wig Bandana",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(952, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats92",
            "name": "Funky Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(953, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats93",
            "name": "Reinforced Headband",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(954, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats94",
            "name": "Shogun Helmet",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(955, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats95",
            "name": "Gilded Headband",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(956, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats96",
            "name": "Bamboo Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(957, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats97",
            "name": "Festive Beast Mask",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(958, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats98",
            "name": "Heiress Headdress",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(959, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats99",
            "name": "Spirited Mane",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(960, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats100",
            "name": "Fiery Mane",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(961, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats101",
            "name": "Guardian Mane",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(962, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats102",
            "name": "Fanned Blossomage",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(963, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats103",
            "name": "Dainty Brim",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(964, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats104",
            "name": "Charcoal Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(965, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats110",
            "name": "Yellow Beanie",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(966, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats112",
            "name": "Deathbringer Hood of Death",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(967, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats113",
            "name": "Pink Beanie",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(968, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats114",
            "name": "True Crown",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(969, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats115",
            "name": "Celebration Mane",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(970, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats116",
            "name": "Goldberry",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(971, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats117",
            "name": "Orange Beanie",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(972, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats118",
            "name": "Windwalker Hood",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(973, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats120",
            "name": "Umbrella Brim",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(974, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats121",
            "name": "Bloo Creamer",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(975, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats122",
            "name": "Arcanist Crown",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(976, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats124",
            "name": "Alpine Beanie",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(977, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats125",
            "name": "Rudolph Antlers",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(978, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats126",
            "name": "Helper Elf Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(979, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats127",
            "name": "Seal Team Skipper Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(980, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats128",
            "name": "Lovely Top Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(981, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats129",
            "name": "Polkadot Beanie",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "AGI": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(982, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats131",
            "name": "Lucky Ducky Brim",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(983, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats132",
            "name": "Time Traveler Top Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(984, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats133",
            "name": "Native Headdress",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(985, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats134",
            "name": "Starry Hairpins",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(986, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats135",
            "name": "Blonde Hairpiece",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(987, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats140",
            "name": "Legion Commander Bicorne",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(988, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats141",
            "name": "Fudd Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(989, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats145",
            "name": "Witch Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "WIS": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(990, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats146",
            "name": "Stiltmole Mask",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 1,
                "AGI": 1,
                "WIS": 1,
                "LUK": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(991, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats147",
            "name": "Warlock Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "WIS": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(992, <WornItemModel>{
            "repository": "HatRackHatRepo",
            "key": "EquipmentHats152",
            "name": "Diggy Diggy Hat",
            "total": WornTotalEnum.HAT_RACK,
            "amounts": {
                "STR": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(993, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape0",
            "name": "Angel Wings",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "LUK": 5,
                "Defence": 10,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(994, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape1",
            "name": "Lava Wings",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Defence": 11,
                "Weapon_Power": 50
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(995, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape2",
            "name": "Easter Egg Backpack",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 5,
                "AGI": 5,
                "WIS": 5,
                "Defence": 10
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(996, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape3",
            "name": "Radiant Amarok Backstabber",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Defence": 50
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(997, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape4",
            "name": "Gilded Efaunt Dislodged Tusks",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 15,
                "AGI": 15,
                "WIS": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(998, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape5",
            "name": "Blighted Chizoar Shard Cape",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Weapon_Power": 3
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(999, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape6",
            "name": "Cascading Scaled Cape of Krieg",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 10,
                "Weapon_Power": 1
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1000, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape7",
            "name": "Molten Cloak",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Defence": 5,
                "Weapon_Power": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1001, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape8",
            "name": "Giant Rose",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 2
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1002, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape9",
            "name": "Giant Violet",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 4
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1003, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape10",
            "name": "Giant Starflower",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Defence": 10,
                "Weapon_Power": 6
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1004, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape11",
            "name": "Riftwalker Wings",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 30,
                "AGI": 30,
                "WIS": 30,
                "LUK": 30,
                "Defence": 60,
                "Weapon_Power": 25
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1005, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape12",
            "name": "Blooming Vine",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 12,
                "AGI": 12,
                "WIS": 12,
                "LUK": 12,
                "Defence": 30,
                "Weapon_Power": 15
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1006, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape13",
            "name": "Eternal Flames of The Divine",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 11,
                "AGI": 11,
                "WIS": 11,
                "LUK": 11,
                "Defence": 25,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1007, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape14",
            "name": "Phoenix Wings",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 40,
                "AGI": 40,
                "WIS": 40,
                "LUK": 40,
                "Weapon_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1008, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape15",
            "name": "Giant Nightshade",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 2,
                "AGI": 2,
                "WIS": 2,
                "Weapon_Power": 5
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1009, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape16",
            "name": "Timeless Watch",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 50,
                "AGI": 50,
                "WIS": 50,
                "LUK": 50,
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1010, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape17",
            "name": "Gilded Emperor Wings",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 15,
                "AGI": 15,
                "WIS": 15,
                "LUK": 15,
                "Weapon_Power": 8
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1011, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape18",
            "name": "Chains of the Gilded Vaultguard",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "STR": 10,
                "AGI": 10,
                "WIS": 10,
                "LUK": 30,
                "Defence": 25,
                "Weapon_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1012, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape19",
            "name": "Dragonroll Mantlepiece",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "LUK": 50,
                "Defence": 10,
                "Weapon_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1013, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape20",
            "name": "Beeg Egg",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Weapon_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1014, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape21",
            "name": "Crystal Crescent",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Weapon_Power": 30
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1015, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape22",
            "name": "Bladed Rucksack",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Weapon_Power": 50
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1016, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape23",
            "name": "Lovely Balloon",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Weapon_Power": 20
            },
            "gate": undefined,
            "inDungeon": false
        }),
        new WornItemBase(1017, <WornItemModel>{
            "repository": "CapeVineCapeRepo",
            "key": "EquipmentCape24",
            "name": "Haven Pickaxe",
            "total": WornTotalEnum.CAPE_VINE,
            "amounts": {
                "Weapon_Power": 10
            },
            "gate": undefined,
            "inDungeon": false
        })    
]
}
