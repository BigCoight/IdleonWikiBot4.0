import { ClamworksScurgeUpgradeRowModel } from '../model/clamworksScurgeUpgradeRowModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class ClamworksScurgeUpgradeRowBase { constructor(public index: number, public data: ClamworksScurgeUpgradeRowModel) { } }



export const initClamworksScurgeUpgrade = () => {
    return [    
        new ClamworksScurgeUpgradeRowBase(0, <ClamworksScurgeUpgradeRowModel>{
            "index": 0,
            "name": new GameText("RECKONING"),
            "description": new GameText("Active clam kills give +$ @  Scurge EXP, with each Scurge Lv earning green pearls!"),
            "bonusPerLevel": 1,
            "cost": 1,
            "levelRequired": 0,
            "curve": undefined,
            "shows": "the players on the map",
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(1, <ClamworksScurgeUpgradeRowModel>{
            "index": 1,
            "name": new GameText("PEARL INFECTION"),
            "description": new GameText("Increases the value of all pearls found by }x"),
            "bonusPerLevel": 50,
            "cost": 1,
            "levelRequired": 5,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(2, <ClamworksScurgeUpgradeRowModel>{
            "index": 2,
            "name": new GameText("SELF AFFLICTION"),
            "description": new GameText("Reduce your DMG by $x, and get }x more Scurge EXP! (Hold down to reset)"),
            "bonusPerLevel": 200,
            "cost": 1,
            "levelRequired": 10,
            "curve": {
                "kind": "power",
                "per": 100,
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
        new ClamworksScurgeUpgradeRowBase(3, <ClamworksScurgeUpgradeRowModel>{
            "index": 3,
            "name": new GameText("COST DISSOLVING"),
            "description": new GameText("All pearl upgrades are $% cheaper"),
            "bonusPerLevel": 25,
            "cost": 1,
            "levelRequired": 25,
            "curve": {
                "kind": "cheaper",
                "per": 25,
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
        new ClamworksScurgeUpgradeRowBase(4, <ClamworksScurgeUpgradeRowModel>{
            "index": 4,
            "name": new GameText("EVEN BETTER"),
            "description": new GameText("Boost Scurge EXP gain by }x"),
            "bonusPerLevel": 150,
            "cost": 1,
            "levelRequired": 50,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(5, <ClamworksScurgeUpgradeRowModel>{
            "index": 5,
            "name": new GameText("CROSS CULTING"),
            "description": new GameText("Each Upgrade LV on this page lowers cost of the pearl upgrade in the same slot by }x"),
            "bonusPerLevel": 10,
            "cost": 1,
            "levelRequired": 100,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(6, <ClamworksScurgeUpgradeRowModel>{
            "index": 6,
            "name": new GameText("GRAVESTART"),
            "description": new GameText("Start with $% Scurge EXP instead of 0% every time you level up"),
            "bonusPerLevel": 1,
            "cost": 1,
            "levelRequired": 250,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 75,
                "x2": 25,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(7, <ClamworksScurgeUpgradeRowModel>{
            "index": 7,
            "name": new GameText("SWARMING"),
            "description": new GameText("Get a }x Scurge EXP multi for each real player in the map! @ Total Bonus:$x"),
            "bonusPerLevel": 10,
            "cost": 1,
            "levelRequired": 500,
            "curve": undefined,
            "shows": "the players on the map",
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(8, <ClamworksScurgeUpgradeRowModel>{
            "index": 8,
            "name": new GameText("TRUE SCURGE"),
            "description": new GameText("Each Scurge LV gives a }x multiplier to Pearl Value"),
            "bonusPerLevel": 10,
            "cost": 1,
            "levelRequired": 1000,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        })    
]
}
