import { PetMartPoolEntryModel } from '../model/petMartPoolEntryModel';

export class PetMartPoolEntryBase { constructor(public index: number, public data: PetMartPoolEntryModel) { } }



export const initPetMartPoolRepo = () => {
    return [    
        new PetMartPoolEntryBase(0, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Green Mushroom",
            "base": 100,
            "first": "2026-10-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(1, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Purp Mushroom",
            "base": 100,
            "first": "2026-10-19",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(2, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Baby Boa",
            "base": 125,
            "first": "2026-10-15",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(3, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Quenchie",
            "base": 125,
            "first": "2026-10-20",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(4, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Mafioso",
            "base": 150,
            "first": "2026-10-14",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(5, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Poisonic Frog",
            "base": 150,
            "first": "2026-10-21",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(6, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Frog",
            "base": 240,
            "first": "2026-11-11",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(7, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Bloque",
            "base": 250,
            "first": "2026-10-14",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(8, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Sandy Pot",
            "base": 260,
            "first": "2026-10-16",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(9, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Slime",
            "base": 275,
            "first": "2026-10-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(10, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Bored Bean",
            "base": 325,
            "first": "2026-10-28",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(11, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Molti",
            "base": 350,
            "first": "2026-10-21",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(12, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Sheepie",
            "base": 375,
            "first": "2026-11-08",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(13, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Equinox Broadbass",
            "base": 500,
            "first": "2026-10-18",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(14, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Flying Worm",
            "base": 500,
            "first": "2026-10-14",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(15, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Mashed Potato",
            "base": 550,
            "first": "2026-10-15",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(16, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Spearfish",
            "base": 550,
            "first": "2026-10-16",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(17, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Gigafrog",
            "base": 600,
            "first": "2026-10-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(18, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Litterfish",
            "base": 600,
            "first": "2026-10-19",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(19, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Biggole Mole",
            "base": 1150,
            "first": "2026-10-16",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(20, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Eamsy Earl",
            "base": 1150,
            "first": "2026-10-20",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(21, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Crystal Capybara",
            "base": 1200,
            "first": "2026-10-18",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(22, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Crystal Cuttlefish",
            "base": 1200,
            "first": "2026-10-15",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(23, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Crystal Custard",
            "base": 1250,
            "first": "2026-10-24",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(24, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Leek Spirit",
            "base": 1250,
            "first": "2026-10-14",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(25, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Shellslug",
            "base": 1250,
            "first": "2026-10-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(26, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Dedotated Ram",
            "base": 1600,
            "first": "2026-10-18",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(27, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Pufferblob",
            "base": 2750,
            "first": "2026-10-17",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(28, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Rift Jocund",
            "base": 2900,
            "first": "2026-10-15",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(29, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Balloonfish",
            "base": 3100,
            "first": "2026-10-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(30, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Samurai Guardian",
            "base": 3300,
            "first": "2026-10-16",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(31, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Whallamus",
            "base": 3400,
            "first": "2026-11-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(32, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Rift Slug",
            "base": 3500,
            "first": "2026-10-14",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(33, <PetMartPoolEntryModel>{
            "mart": "Pet Mart",
            "name": "Ancient Golem",
            "base": 3800,
            "first": "2026-10-28",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(34, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Santa Snake",
            "base": 450,
            "first": "2026-10-14",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(35, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Valenslime",
            "base": 500,
            "first": "2026-10-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(36, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Frog",
            "base": 600,
            "first": "2026-10-16",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(37, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Purp Mushroom",
            "base": 600,
            "first": "2026-10-14",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(38, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Bloque",
            "base": 700,
            "first": "2026-10-16",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(39, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Sandy Pot",
            "base": 800,
            "first": "2026-10-20",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(40, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Abacus Frog",
            "base": 1000,
            "first": "2026-10-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(41, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Bored Bean",
            "base": 1200,
            "first": "2026-10-15",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(42, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Clammie",
            "base": 1200,
            "first": "2026-10-15",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(43, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Molti",
            "base": 1400,
            "first": "2026-10-14",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(44, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Quenchie",
            "base": 1400,
            "first": "2026-10-25",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(45, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Poisonic Frog",
            "base": 1500,
            "first": "2026-10-18",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(46, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Sheepie",
            "base": 1500,
            "first": "2026-10-17",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(47, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Crystal Custard",
            "base": 1750,
            "first": "2026-10-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(48, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Dedotated Ram",
            "base": 2100,
            "first": "2026-10-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(49, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Cool Bird",
            "base": 2500,
            "first": "2026-10-14",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(50, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Gelatinous Cuboid",
            "base": 2500,
            "first": "2026-10-17",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(51, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Magician Grub",
            "base": 2500,
            "first": "2026-10-21",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(52, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Rift Slug",
            "base": 2500,
            "first": "2026-11-08",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(53, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Squirrel",
            "base": 2700,
            "first": "2026-10-19",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(54, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Whale",
            "base": 2800,
            "first": "2026-10-19",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(55, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Leek Spirit",
            "base": 2900,
            "first": "2026-10-15",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(56, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "King Doot",
            "base": 3000,
            "first": "2026-10-18",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(57, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Mr Pig",
            "base": 3500,
            "first": "2026-10-24",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(58, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Pufferblob",
            "base": 3500,
            "first": "2026-10-22",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(59, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Rift Hivemind",
            "base": 3500,
            "first": "2026-12-16",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(60, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Boomy Mine",
            "base": 3700,
            "first": "2026-10-23",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(61, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Smoke Devil",
            "base": 3750,
            "first": "2026-11-02",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(62, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Samurai Guardian",
            "base": 3800,
            "first": "2026-10-21",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(63, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Crystal Glunko",
            "base": 4000,
            "first": "2026-10-13",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(64, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Royal Egg",
            "base": 4300,
            "first": "2026-10-14",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(65, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Bubba the Seal",
            "base": 4500,
            "first": "2026-10-16",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(66, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Ancient Golem",
            "base": 4700,
            "first": "2026-10-15",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(67, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Magni Pufferfin",
            "base": 4750,
            "first": "2026-10-17",
            "since": "2026-10-13"
        }),
        new PetMartPoolEntryBase(68, <PetMartPoolEntryModel>{
            "mart": "Pet Mart+",
            "name": "Imperial Ogre",
            "base": 5500,
            "first": "2026-10-27",
            "since": "2026-10-13"
        })    
]
}
