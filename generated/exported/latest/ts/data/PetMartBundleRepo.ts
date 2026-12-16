import { GameText } from '../model/gameText';
import { PetMartBundleModel } from '../model/petMartBundleModel';

export class PetMartBundleBase { constructor(public index: number, public data: PetMartBundleModel) { } }



export const initPetMartBundleRepo = () => {
    return [    
        new PetMartBundleBase(0, <PetMartBundleModel>{
            "name": new GameText("CRYOLOGY_PACK"),
            "pet": "Cryosnake",
            "offered": 1,
            "gems": 1000,
            "crystals": 500,
            "priceDollars": 4
        }),
        new PetMartBundleBase(1, <PetMartBundleModel>{
            "name": new GameText("MAMA_TROLL_PACK"),
            "pet": "Mama Troll",
            "offered": 2,
            "gems": 5250,
            "crystals": 2650,
            "priceDollars": 25
        }),
        new PetMartBundleBase(2, <PetMartBundleModel>{
            "name": new GameText("MANTA_RAY_PACK"),
            "pet": "Mantaray",
            "offered": 3,
            "gems": 4100,
            "crystals": 2000,
            "priceDollars": 19
        }),
        new PetMartBundleBase(3, <PetMartBundleModel>{
            "name": new GameText("KOISOME_PACK:"),
            "pet": "Koi Fish",
            "offered": 4,
            "gems": 3400,
            "crystals": 1350,
            "priceDollars": 13
        }),
        new PetMartBundleBase(4, <PetMartBundleModel>{
            "name": new GameText("PIRATE_PACK"),
            "pet": "Pirate Deckhand",
            "offered": 5,
            "gems": 5500,
            "crystals": 3100,
            "priceDollars": 30
        }),
        new PetMartBundleBase(5, <PetMartBundleModel>{
            "name": new GameText("HIVEMIND_PACK"),
            "pet": "Rift Hivemind",
            "offered": 6,
            "gems": 4700,
            "crystals": 2500,
            "priceDollars": 23
        }),
        new PetMartBundleBase(6, <PetMartBundleModel>{
            "name": new GameText("MECHANIC_PACK"),
            "pet": "Mechanical Mouse",
            "offered": 7,
            "gems": 1450,
            "crystals": 700,
            "priceDollars": 6
        }),
        new PetMartBundleBase(7, <PetMartBundleModel>{
            "name": new GameText("NIGHTMARE_PACK"),
            "pet": "Rift Stalker",
            "offered": 8,
            "gems": 6600,
            "crystals": 3600,
            "priceDollars": 35
        }),
        new PetMartBundleBase(8, <PetMartBundleModel>{
            "name": new GameText("CLAMMIE_PACK"),
            "pet": "Clammie",
            "offered": 9,
            "gems": 1250,
            "crystals": 750,
            "priceDollars": 5
        }),
        new PetMartBundleBase(9, <PetMartBundleModel>{
            "name": new GameText("KING_DOOT_PACK"),
            "pet": "King Doot",
            "offered": 10,
            "gems": 2500,
            "crystals": 1000,
            "priceDollars": 10
        }),
        new PetMartBundleBase(10, <PetMartBundleModel>{
            "name": new GameText("BABY_TROLL_PACK"),
            "pet": "Baby Troll",
            "offered": 11,
            "gems": 2600,
            "crystals": 1100,
            "priceDollars": 10
        }),
        new PetMartBundleBase(11, <PetMartBundleModel>{
            "name": new GameText("JELLY_JOY_PACK:"),
            "pet": "Jellofish",
            "offered": 12,
            "gems": 2500,
            "crystals": 800,
            "priceDollars": 7
        }),
        new PetMartBundleBase(12, <PetMartBundleModel>{
            "name": new GameText("NEONSCALE_PACK"),
            "pet": "Neonscale",
            "offered": 13,
            "gems": 4200,
            "crystals": 2100,
            "priceDollars": 20
        }),
        new PetMartBundleBase(13, <PetMartBundleModel>{
            "name": new GameText("DREADNAUGHT_PACK"),
            "pet": "Dreadnaught Captain",
            "offered": 14,
            "gems": 10000,
            "crystals": 5500,
            "priceDollars": 50
        }),
        new PetMartBundleBase(14, <PetMartBundleModel>{
            "name": new GameText("MAGNIFISH_PACK"),
            "pet": "Magni Pufferfin",
            "offered": undefined,
            "gems": 8200,
            "crystals": 4500,
            "priceDollars": 40
        }),
        new PetMartBundleBase(15, <PetMartBundleModel>{
            "name": new GameText("GLOWING_PACK"),
            "pet": "Glowfish",
            "offered": undefined,
            "gems": 5300,
            "crystals": 2500,
            "priceDollars": 27
        }),
        new PetMartBundleBase(16, <PetMartBundleModel>{
            "name": new GameText("ANCIENT_PACK"),
            "pet": "Ancientfish",
            "offered": undefined,
            "gems": 5250,
            "crystals": 3000,
            "priceDollars": 34
        })    
]
}
