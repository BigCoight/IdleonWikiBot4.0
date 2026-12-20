import { StandBonusModel } from '../model/standBonusModel';
import { StandItemModel } from '../model/standItemModel';

export class StandItemBase { constructor(public index: number, public data: StandItemModel) { } }



export const initHatRackHatRepo = () => {
    return [    
        new StandItemBase(0, <StandItemModel>{
            "item": "EquipmentHatsBeg1",
            "displayName": "Ice Cream Sundae",
            "bonuses": [
                {
                    "bonus": "%_MONEY",
                    "value": 25,
                    "words": "% Money"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(1, <StandItemModel>{
            "item": "EquipmentHats10",
            "displayName": "Pink Headband",
            "bonuses": [
                {
                    "bonus": "%_MASTERCLASS_DROPS",
                    "value": 4,
                    "words": "% Masterclass Drops"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(2, <StandItemModel>{
            "item": "EquipmentHats84",
            "displayName": "The Crow Perch",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 1,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(3, <StandItemModel>{
            "item": "EquipmentHats21",
            "displayName": "Birthday Hat",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 5,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(4, <StandItemModel>{
            "item": "EquipmentHats24",
            "displayName": "Farmer Brimest",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 5,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(5, <StandItemModel>{
            "item": "EquipmentHats107",
            "displayName": "Shiny Bored Beanie",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 1,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(6, <StandItemModel>{
            "item": "EquipmentHats42",
            "displayName": "Santa Hat",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 5,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(7, <StandItemModel>{
            "item": "EquipmentHats111",
            "displayName": "Epic Santa Hat",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 10,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(8, <StandItemModel>{
            "item": "EquipmentHats51",
            "displayName": "Big Pretty Bow",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 5,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(9, <StandItemModel>{
            "item": "EquipmentHats55",
            "displayName": "Steam Cap",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 3,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(10, <StandItemModel>{
            "item": "EquipmentHats108",
            "displayName": "3rd Anniversary Ice Cream Topper",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 4,
                    "words": "% XP From Monsters"
                },
                {
                    "bonus": "%_DROP_RATE",
                    "value": 3,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(11, <StandItemModel>{
            "item": "EquipmentHats56",
            "displayName": "Bunny Ears",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 4,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(12, <StandItemModel>{
            "item": "EquipmentHats63",
            "displayName": "Summer Shell",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 5,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(13, <StandItemModel>{
            "item": "EquipmentHats64",
            "displayName": "Nuget Cake Fedora",
            "bonuses": [
                {
                    "bonus": "%_MULTIKILL",
                    "value": 15,
                    "words": "% Multikill"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(14, <StandItemModel>{
            "item": "EquipmentHats66",
            "displayName": "Honker Hat",
            "bonuses": [
                {
                    "bonus": "%_MONEY",
                    "value": 20,
                    "words": "% Money"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(15, <StandItemModel>{
            "item": "EquipmentHats67",
            "displayName": "Acorn Topper",
            "bonuses": [
                {
                    "bonus": "%_SKILL_EXP",
                    "value": 15,
                    "words": "% Skill Exp"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(16, <StandItemModel>{
            "item": "EquipmentHats75",
            "displayName": "Apple Launch Hat",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 5,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(17, <StandItemModel>{
            "item": "EquipmentHats76",
            "displayName": "Funny Hat",
            "bonuses": [
                {
                    "bonus": "%_SKILL_EFFICIENCY",
                    "value": 6,
                    "words": "% Skill Efficiency"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(18, <StandItemModel>{
            "item": "EquipmentHats78",
            "displayName": "Meteorhead",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 5,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(19, <StandItemModel>{
            "item": "EquipmentHats79",
            "displayName": "Ice Guard Helmet",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 5,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(20, <StandItemModel>{
            "item": "EquipmentHats31",
            "displayName": "Smitty's Bubble Blowing Hat",
            "bonuses": [
                {
                    "bonus": "%_SKILL_EFFICIENCY",
                    "value": 3,
                    "words": "% Skill Efficiency"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(21, <StandItemModel>{
            "item": "EquipmentHats32",
            "displayName": "Bandit Bob Mask",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 2,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(22, <StandItemModel>{
            "item": "EquipmentHats33",
            "displayName": "Paper Bag",
            "bonuses": [
                {
                    "bonus": "%_BONUS_MONEY",
                    "value": 10,
                    "words": "% Bonus Money"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(23, <StandItemModel>{
            "item": "EquipmentHats34",
            "displayName": "Parasite",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 3,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(24, <StandItemModel>{
            "item": "EquipmentHats35",
            "displayName": "Diamond Horns",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 8,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(25, <StandItemModel>{
            "item": "EquipmentHats36",
            "displayName": "Halloween Pumpkin",
            "bonuses": [],
            "autoDeposit": true
        }),
        new StandItemBase(26, <StandItemModel>{
            "item": "EquipmentHats40",
            "displayName": "Pardoned Turkey",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 2,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(27, <StandItemModel>{
            "item": "EquipmentHats37",
            "displayName": "Hotdog Hero",
            "bonuses": [
                {
                    "bonus": "%_SKILL_EFFICIENCY",
                    "value": 5,
                    "words": "% Skill Efficiency"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(28, <StandItemModel>{
            "item": "EquipmentHats38",
            "displayName": "Invisible Hat",
            "bonuses": [],
            "autoDeposit": true
        }),
        new StandItemBase(29, <StandItemModel>{
            "item": "EquipmentHats46",
            "displayName": "Strawbiggy",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 4,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(30, <StandItemModel>{
            "item": "EquipmentHats47",
            "displayName": "Pop Cat",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 3,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(31, <StandItemModel>{
            "item": "EquipmentHats48",
            "displayName": "Dairy Dunk",
            "bonuses": [
                {
                    "bonus": "%_SKILL_EFFICIENCY",
                    "value": 5,
                    "words": "% Skill Efficiency"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(32, <StandItemModel>{
            "item": "EquipmentHats49",
            "displayName": "The Classic",
            "bonuses": [
                {
                    "bonus": "%_AFK_GAINS_MULTI",
                    "value": 2,
                    "words": "% Afk Gains Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(33, <StandItemModel>{
            "item": "EquipmentHats50",
            "displayName": "Green Beanie",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 3,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(34, <StandItemModel>{
            "item": "EquipmentHats43",
            "displayName": "Snowman",
            "bonuses": [],
            "autoDeposit": true
        }),
        new StandItemBase(35, <StandItemModel>{
            "item": "EquipmentHats45",
            "displayName": "Giftmas Tree",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 10,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(36, <StandItemModel>{
            "item": "EquipmentHats57",
            "displayName": "Big Bunny",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 11,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(37, <StandItemModel>{
            "item": "EquipmentHats62",
            "displayName": "Fluffy Ramsy",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 11,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(38, <StandItemModel>{
            "item": "EquipmentHats65",
            "displayName": "The Red Boaty",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 15,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(39, <StandItemModel>{
            "item": "EquipmentHats69",
            "displayName": "Giftmas Snoozy Cap",
            "bonuses": [
                {
                    "bonus": "%_ALL_AFK_GAIN",
                    "value": 10,
                    "words": "% All Afk Gain"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(40, <StandItemModel>{
            "item": "EquipmentHats80",
            "displayName": "Corgi Topper",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 2,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(41, <StandItemModel>{
            "item": "EquipmentHats109",
            "displayName": "Husky Hat",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 2,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(42, <StandItemModel>{
            "item": "EquipmentHats81",
            "displayName": "Siege Captain Cap",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 10,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(43, <StandItemModel>{
            "item": "EquipmentHats82",
            "displayName": "Ele Sorcerer Pointed Hat",
            "bonuses": [
                {
                    "bonus": "%_ALL_STATS",
                    "value": 5,
                    "words": "% All Stats"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(44, <StandItemModel>{
            "item": "EquipmentHats85",
            "displayName": "Bedsheet with Holes",
            "bonuses": [
                {
                    "bonus": "%_BONUS_KILLS",
                    "value": 2,
                    "words": "% Bonus Kills"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(45, <StandItemModel>{
            "item": "EquipmentHats86",
            "displayName": "Carrotman Mask",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE_MULTI",
                    "value": 1,
                    "words": "% Drop Rate Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(46, <StandItemModel>{
            "item": "EquipmentHats87",
            "displayName": "Glublin Mask",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 1,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(47, <StandItemModel>{
            "item": "EquipmentHats88",
            "displayName": "Bloque Mask",
            "bonuses": [
                {
                    "bonus": "%_BONUS_KILLS",
                    "value": 1,
                    "words": "% Bonus Kills"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(48, <StandItemModel>{
            "item": "EquipmentHats89",
            "displayName": "Borzoi Topper",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 1,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(49, <StandItemModel>{
            "item": "EquipmentHats90",
            "displayName": "Straw Hat",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 5,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(50, <StandItemModel>{
            "item": "EquipmentHats91",
            "displayName": "Wig Bandana",
            "bonuses": [
                {
                    "bonus": "%_SKILL_EFFICIENCY",
                    "value": 5,
                    "words": "% Skill Efficiency"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(51, <StandItemModel>{
            "item": "EquipmentHats92",
            "displayName": "Funky Hat",
            "bonuses": [
                {
                    "bonus": "%_AFK_GAINS_MULTI",
                    "value": 1,
                    "words": "% Afk Gains Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(52, <StandItemModel>{
            "item": "EquipmentHats93",
            "displayName": "Reinforced Headband",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 2,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(53, <StandItemModel>{
            "item": "EquipmentHats94",
            "displayName": "Shogun Helmet",
            "bonuses": [
                {
                    "bonus": "%_DIVINITY_EXP",
                    "value": 15,
                    "words": "% Divinity Exp"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(54, <StandItemModel>{
            "item": "EquipmentHats95",
            "displayName": "Gilded Headband",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 1,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(55, <StandItemModel>{
            "item": "EquipmentHats96",
            "displayName": "Bamboo Hat",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE_MULTI",
                    "value": 1,
                    "words": "% Drop Rate Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(56, <StandItemModel>{
            "item": "EquipmentHats97",
            "displayName": "Festive Beast Mask",
            "bonuses": [
                {
                    "bonus": "%_BONUS_MONEY",
                    "value": 15,
                    "words": "% Bonus Money"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(57, <StandItemModel>{
            "item": "EquipmentHats98",
            "displayName": "Heiress Headdress",
            "bonuses": [
                {
                    "bonus": "%_MASTERCLASS_DROPS",
                    "value": 5,
                    "words": "% Masterclass Drops"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(58, <StandItemModel>{
            "item": "EquipmentHats99",
            "displayName": "Spirited Mane",
            "bonuses": [
                {
                    "bonus": "%_AFK_GAINS_MULTI",
                    "value": 1,
                    "words": "% Afk Gains Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(59, <StandItemModel>{
            "item": "EquipmentHats100",
            "displayName": "Fiery Mane",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 1,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(60, <StandItemModel>{
            "item": "EquipmentHats101",
            "displayName": "Guardian Mane",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 1,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(61, <StandItemModel>{
            "item": "EquipmentHats102",
            "displayName": "Fanned Blossomage",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE_MULTI",
                    "value": 2,
                    "words": "% Drop Rate Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(62, <StandItemModel>{
            "item": "EquipmentHats103",
            "displayName": "Dainty Brim",
            "bonuses": [
                {
                    "bonus": "%_MASTERCLASS_DROPS",
                    "value": 1,
                    "words": "% Masterclass Drops"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(63, <StandItemModel>{
            "item": "EquipmentHats104",
            "displayName": "Charcoal Hat",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 2,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(64, <StandItemModel>{
            "item": "EquipmentHats110",
            "displayName": "Yellow Beanie",
            "bonuses": [
                {
                    "bonus": "%_BONUS_KILLS",
                    "value": 2,
                    "words": "% Bonus Kills"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(65, <StandItemModel>{
            "item": "EquipmentHats112",
            "displayName": "Deathbringer Hood of Death",
            "bonuses": [
                {
                    "bonus": "%_EXTRA_BONES",
                    "value": 25,
                    "words": "% Extra Bones"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(66, <StandItemModel>{
            "item": "EquipmentHats113",
            "displayName": "Pink Beanie",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 5,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(67, <StandItemModel>{
            "item": "EquipmentHats114",
            "displayName": "True Crown",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 150,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(68, <StandItemModel>{
            "item": "EquipmentHats115",
            "displayName": "Celebration Mane",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 10,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(69, <StandItemModel>{
            "item": "EquipmentHats116",
            "displayName": "Goldberry",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 10,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(70, <StandItemModel>{
            "item": "EquipmentHats117",
            "displayName": "Orange Beanie",
            "bonuses": [
                {
                    "bonus": "%_ALL_STATS",
                    "value": 2,
                    "words": "% All Stats"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(71, <StandItemModel>{
            "item": "EquipmentHats118",
            "displayName": "Windwalker Hood",
            "bonuses": [
                {
                    "bonus": "%_DUST_MULTI",
                    "value": 25,
                    "words": "% Dust Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(72, <StandItemModel>{
            "item": "EquipmentHats120",
            "displayName": "Umbrella Brim",
            "bonuses": [
                {
                    "bonus": "%_BONUS_MONEY",
                    "value": 10,
                    "words": "% Bonus Money"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(73, <StandItemModel>{
            "item": "EquipmentHats121",
            "displayName": "Bloo Creamer",
            "bonuses": [
                {
                    "bonus": "%_SKILL_EXP",
                    "value": 15,
                    "words": "% Skill Exp"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(74, <StandItemModel>{
            "item": "EquipmentHats122",
            "displayName": "Arcanist Crown",
            "bonuses": [
                {
                    "bonus": "%_EXTRA_TACHYONS",
                    "value": 25,
                    "words": "% Extra Tachyons"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(75, <StandItemModel>{
            "item": "EquipmentHats124",
            "displayName": "Alpine Beanie",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 10,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(76, <StandItemModel>{
            "item": "EquipmentHats125",
            "displayName": "Rudolph Antlers",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 1,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(77, <StandItemModel>{
            "item": "EquipmentHats126",
            "displayName": "Helper Elf Hat",
            "bonuses": [
                {
                    "bonus": "%_DIVINITY_EXP",
                    "value": 2,
                    "words": "% Divinity Exp"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(78, <StandItemModel>{
            "item": "EquipmentHats127",
            "displayName": "Seal Team Skipper Hat",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 100,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(79, <StandItemModel>{
            "item": "EquipmentHats128",
            "displayName": "Lovely Top Hat",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 1,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(80, <StandItemModel>{
            "item": "EquipmentHats129",
            "displayName": "Polkadot Beanie",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 1,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(81, <StandItemModel>{
            "item": "EquipmentHats130",
            "displayName": "Leprechaun Hat",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 2,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(82, <StandItemModel>{
            "item": "EquipmentHats131",
            "displayName": "Lucky Ducky Brim",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 1,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(83, <StandItemModel>{
            "item": "EquipmentHats132",
            "displayName": "Time Traveler Top Hat",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 30,
                    "words": "% Class Exp Multi"
                },
                {
                    "bonus": "%_BONUS_KILLS",
                    "value": 30,
                    "words": "% Bonus Kills"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(84, <StandItemModel>{
            "item": "EquipmentHats133",
            "displayName": "Native Headdress",
            "bonuses": [
                {
                    "bonus": "%_SKILL_EXP",
                    "value": 1,
                    "words": "% Skill Exp"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(85, <StandItemModel>{
            "item": "EquipmentHats134",
            "displayName": "Starry Hairpins",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 1,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(86, <StandItemModel>{
            "item": "EquipmentHats135",
            "displayName": "Blonde Hairpiece",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 1,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(87, <StandItemModel>{
            "item": "EquipmentHats139",
            "displayName": "Sun Hat",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 1,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(88, <StandItemModel>{
            "item": "EquipmentHats140",
            "displayName": "Legion Commander Bicorne",
            "bonuses": [
                {
                    "bonus": "%_MARBLE_DROP",
                    "value": 3,
                    "words": "% Marble Drop"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(89, <StandItemModel>{
            "item": "EquipmentHats141",
            "displayName": "Fudd Hat",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 1,
                    "words": "% Damage Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(90, <StandItemModel>{
            "item": "EquipmentHats145",
            "displayName": "Witch Hat",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 1,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(91, <StandItemModel>{
            "item": "EquipmentHats146",
            "displayName": "Stiltmole Mask",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 1,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(92, <StandItemModel>{
            "item": "EquipmentHats147",
            "displayName": "Warlock Hat",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 50,
                    "words": "% Damage Multi"
                },
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 50,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(93, <StandItemModel>{
            "item": "EquipmentHats152",
            "displayName": "Diggy Diggy Hat",
            "bonuses": [
                {
                    "bonus": "%_EXTRA_MINING_EFF",
                    "value": 400,
                    "words": "% Extra Mining Eff"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(94, <StandItemModel>{
            "item": "EquipmentHats153",
            "displayName": "Comfy Fur Hat",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 1,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        })    
]
}
