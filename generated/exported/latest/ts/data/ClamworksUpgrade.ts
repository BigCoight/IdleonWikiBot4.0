import { ClamworksUpgradeRowModel } from '../model/clamworksUpgradeRowModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class ClamworksUpgradeRowBase { constructor(public index: number, public data: ClamworksUpgradeRowModel) { } }



export const initClamworksUpgrade = () => {
    return [    
        new ClamworksUpgradeRowBase(0, <ClamworksUpgradeRowModel>{
            "index": 0,
            "name": new GameText("PEARL VALUE"),
            "description": new GameText("Pearls you find are worth $ instead of just 1"),
            "bonusPerLevel": 1,
            "costGrowth": 1.2,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(1, <ClamworksUpgradeRowModel>{
            "index": 1,
            "name": new GameText("CLAM COMRADES"),
            "description": new GameText("Increases the total number of clams on the map to $"),
            "bonusPerLevel": 1,
            "costGrowth": 5,
            "curve": undefined,
            "shows": undefined,
            "formula": "floor(min(25, 2 + L))"
        }),
        new ClamworksUpgradeRowBase(2, <ClamworksUpgradeRowModel>{
            "index": 2,
            "name": new GameText("LUCKY DAY"),
            "description": new GameText("Pearls have a $% chance to be worth 10x when picked up!"),
            "bonusPerLevel": 3,
            "costGrowth": 1.5,
            "curve": {
                "kind": "cheaper",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(3, <ClamworksUpgradeRowModel>{
            "index": 3,
            "name": new GameText("MULTI-SCALPING"),
            "description": new GameText("Boosts pearl value based on your Multikill! Currently gives }x"),
            "bonusPerLevel": 1,
            "costGrowth": 1.4,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(4, <ClamworksUpgradeRowModel>{
            "index": 4,
            "name": new GameText("FRUGALITY"),
            "description": new GameText("All upgrades are $% cheaper"),
            "bonusPerLevel": 12,
            "costGrowth": 1.15,
            "curve": {
                "kind": "cheaper",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(5, <ClamworksUpgradeRowModel>{
            "index": 5,
            "name": new GameText("PURE PEARLS"),
            "description": new GameText("Clams now drop pure pearls! These are worth $x more than normal!"),
            "bonusPerLevel": 50,
            "costGrowth": 1.5,
            "curve": {
                "kind": "add",
                "per": 50,
                "base": 50,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(6, <ClamworksUpgradeRowModel>{
            "index": 6,
            "name": new GameText("ENCYSTATION UP"),
            "description": new GameText("Boosts the drop rate of pearls by }x"),
            "bonusPerLevel": 10,
            "costGrowth": 1.35,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(7, <ClamworksUpgradeRowModel>{
            "index": 7,
            "name": new GameText("SHINIER PEARLS"),
            "description": new GameText("Increases the value of all pearls found by }x"),
            "bonusPerLevel": 10,
            "costGrowth": 1.25,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(8, <ClamworksUpgradeRowModel>{
            "index": 8,
            "name": new GameText("ANTI INFLATION"),
            "description": new GameText("All upgrades are }x cheaper"),
            "bonusPerLevel": 16,
            "costGrowth": 1.22,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        })    
]
}
