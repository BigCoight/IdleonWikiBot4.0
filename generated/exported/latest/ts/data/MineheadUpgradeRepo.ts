import { SushiStationUpgradeModel } from '../model/sushiStationUpgradeModel';

export class SushiStationUpgradeBase { constructor(public index: number, public data: SushiStationUpgradeModel) { } }



export const initMineheadUpgradeRepo = () => {
    return [    
        new SushiStationUpgradeBase(0, <SushiStationUpgradeModel>{
            "name": "Base Damage I",
            "baseCost": 9999,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 0,
            "description": "Boosts your base damage in the classic game of Depth Charge by +{",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(1, <SushiStationUpgradeModel>{
            "name": "Numbahs",
            "baseCost": 17,
            "costScaling": 6,
            "maxLevel": 1,
            "x1": 0,
            "description": "Increase the max possible Tile Number you can find to $! These are a MULTI for damage!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(2, <SushiStationUpgradeModel>{
            "name": "Grid Expansion",
            "baseCost": 16,
            "costScaling": 7.5,
            "maxLevel": 1,
            "x1": 0,
            "description": "$",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(3, <SushiStationUpgradeModel>{
            "name": "Bettah Numbahs",
            "baseCost": 9999,
            "costScaling": 1.15,
            "maxLevel": 10,
            "x1": 0,
            "description": "Boosts your odds of getting bigger Tile Numbers by }x",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(4, <SushiStationUpgradeModel>{
            "name": "Mega Damage I",
            "baseCost": 9999,
            "costScaling": 1.12,
            "maxLevel": 5,
            "x1": 0,
            "description": "Permanently increases all damage you deal in the classic game of Depth Charge by +{%",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(5, <SushiStationUpgradeModel>{
            "name": "Miney Farmey I",
            "baseCost": 9999,
            "costScaling": 1.1,
            "maxLevel": 10,
            "x1": 0,
            "description": "Boosts the amount of Mine Currency you generate per hour by +{%",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(6, <SushiStationUpgradeModel>{
            "name": "Extra Lives",
            "baseCost": 7,
            "costScaling": 250,
            "maxLevel": 1,
            "x1": 0,
            "description": "Start each game with +1 extra life!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(7, <SushiStationUpgradeModel>{
            "name": "Base Damage II",
            "baseCost": 9999,
            "costScaling": 1.1,
            "maxLevel": 3,
            "x1": 0,
            "description": "Boosts your base damage in the classic game of Depth Charge by +{",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(8, <SushiStationUpgradeModel>{
            "name": "Golden Tiles",
            "baseCost": 16,
            "costScaling": 8,
            "maxLevel": 1,
            "x1": 0,
            "description": "Click on up to { Golden Tiles per game, which are guaranteed to be safe from Depth Charges!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(9, <SushiStationUpgradeModel>{
            "name": "Big Hit Combos",
            "baseCost": 9999,
            "costScaling": 1.3,
            "maxLevel": 1,
            "x1": 0,
            "description": "Increases damage by +{% for every tile revealed, resetting at the start of each turn.",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(10, <SushiStationUpgradeModel>{
            "name": "Boom Blocker",
            "baseCost": 2,
            "costScaling": 1000000000,
            "maxLevel": 1,
            "x1": 0,
            "description": "Start each game of Depth Charge with +{ Blocks. Depth Charges HATE this feature!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(11, <SushiStationUpgradeModel>{
            "name": "Final Round Fury",
            "baseCost": 9999,
            "costScaling": 1.3,
            "maxLevel": 2,
            "x1": 0,
            "description": "Your damage is }x higher when down to your last life!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(12, <SushiStationUpgradeModel>{
            "name": "Multiplier Madness",
            "baseCost": 10,
            "costScaling": 35,
            "maxLevel": 1,
            "x1": 0,
            "description": "You can now find Multiplier Tiles, up to $! These multiply damage for the current turn.",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(13, <SushiStationUpgradeModel>{
            "name": "Moar Moar Multi's",
            "baseCost": 9999,
            "costScaling": 1.15,
            "maxLevel": 6,
            "x1": 0,
            "description": "Boosts your odds of getting bigger Multiplier Tiles by }x",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(14, <SushiStationUpgradeModel>{
            "name": "Triple Crown Hunter",
            "baseCost": 250,
            "costScaling": 1.16,
            "maxLevel": 1,
            "x1": 0,
            "description": "Tiles can now have a Blue Crown background, reveal 3 to multiply current damage by $",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(15, <SushiStationUpgradeModel>{
            "name": "Crown Craze",
            "baseCost": 100,
            "costScaling": 1.4,
            "maxLevel": 1,
            "x1": 0,
            "description": "Boosts your odds of revealing Blue Crown backgrounds by }x",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(16, <SushiStationUpgradeModel>{
            "name": "Legal Cheating Button",
            "baseCost": 20,
            "costScaling": 6,
            "maxLevel": 1,
            "x1": 0,
            "description": "Reveals a Depth Charges, has { uses, but has a 25% chance to break until next turn!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(17, <SushiStationUpgradeModel>{
            "name": "Awesome Additives",
            "baseCost": 10,
            "costScaling": 35,
            "maxLevel": 1,
            "x1": 0,
            "description": "You can now find Additive Tiles, up to $! These boost your damage for the ENTIRE game!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(18, <SushiStationUpgradeModel>{
            "name": "Always Adding",
            "baseCost": 9999,
            "costScaling": 1.15,
            "maxLevel": 5,
            "x1": 0,
            "description": "Boosts your odds of revealing bigger Additive Tiles by }x",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(19, <SushiStationUpgradeModel>{
            "name": "Clutch Overtime Block",
            "baseCost": 1,
            "costScaling": 100000,
            "maxLevel": 1,
            "x1": 0,
            "description": "When down to your last life, get +{ Block! Depth Charges STILL HATE this feature!!!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(20, <SushiStationUpgradeModel>{
            "name": "Classic Flags",
            "baseCost": 8,
            "costScaling": 500,
            "maxLevel": 1,
            "x1": 0,
            "description": "You can place down { Flags, which show the amount of surrounding Depth Charges!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(21, <SushiStationUpgradeModel>{
            "name": "Mega Damage II",
            "baseCost": 9999,
            "costScaling": 1.1,
            "maxLevel": 20,
            "x1": 0,
            "description": "Permanently increases all damage you deal in the classic game of Depth Charge by +{%",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(22, <SushiStationUpgradeModel>{
            "name": "Miney Farmey II",
            "baseCost": 9999,
            "costScaling": 1.15,
            "maxLevel": 15,
            "x1": 0,
            "description": "Boosts the amount of Mine Currency you generate per hour by +{%",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(23, <SushiStationUpgradeModel>{
            "name": "Jackpot Time",
            "baseCost": 9999,
            "costScaling": 1.14,
            "maxLevel": 1,
            "x1": 0,
            "description": "Boosts your odds of finding Jackpot tiles! You've currently got a 1 in $ chance!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(24, <SushiStationUpgradeModel>{
            "name": "Record Breaking Jackpots",
            "baseCost": 6,
            "costScaling": 1000,
            "maxLevel": 1,
            "x1": 0,
            "description": "Jackpot Tiles now reveal $ tiles when found!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(25, <SushiStationUpgradeModel>{
            "name": "Base Damage III",
            "baseCost": 9999,
            "costScaling": 1.1,
            "maxLevel": 12,
            "x1": 0,
            "description": "Boosts your base damage in the classic game of Depth Charge by +{",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(26, <SushiStationUpgradeModel>{
            "name": "El' Cheapo Upgrado",
            "baseCost": 9999,
            "costScaling": 1.15,
            "maxLevel": 1,
            "x1": 0,
            "description": "All upgrades are $% cheaper, now and forever!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(27, <SushiStationUpgradeModel>{
            "name": "Mega Damage III",
            "baseCost": 9999,
            "costScaling": 1.12,
            "maxLevel": 50,
            "x1": 0,
            "description": "Permanently increases all damage you deal in the classic game of Depth Charge by +{%",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(28, <SushiStationUpgradeModel>{
            "name": "Miney Damagey Synergy",
            "baseCost": 9999,
            "costScaling": 1.25,
            "maxLevel": 2,
            "x1": 0,
            "description": "$",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(29, <SushiStationUpgradeModel>{
            "name": "Rift Guy's Upgrade",
            "baseCost": 0,
            "costScaling": 9999999,
            "maxLevel": 1,
            "x1": 0,
            "description": "Uh, yea. This is MY upgrade, NOT yours. I maxed it out because I'm me, duh.",
            "displayOrder": 0
        })    
]
}
