import { KillroyRoomDropModel } from '../model/killroyRoomDropModel';
import { KillroyRoomTermModel } from '../model/killroyRoomTermModel';
import { KillroyRoomUpgradeModel } from '../model/killroyRoomUpgradeModel';

export class KillroyRoomUpgradeBase { constructor(public index: number, public data: KillroyRoomUpgradeModel) { } }



export const initKillroyRoomUpgradeFacts = () => {
    return [    
        new KillroyRoomUpgradeBase(0, <KillroyRoomUpgradeModel>{
            "position": 0,
            "slot": 106,
            "name": "Run time",
            "picture": "Killroy Upgrade 1.png",
            "runsToUnlock": 0,
            "kind": "value",
            "formula": "100 + L",
            "terms": [
                {
                    "symbol": "S",
                    "means": "the level of the Equinox upgrade Shades of K",
                    "runAt": 0
                }
            ],
            "needsLevel": false,
            "atLevelOne": 101,
            "perLevel": 1,
            "capLevel": undefined,
            "drops": [],
            "itemCycle": [],
            "offered": "round(3 + S)"
        }),
        new KillroyRoomUpgradeBase(1, <KillroyRoomUpgradeModel>{
            "position": 1,
            "slot": 107,
            "name": "Talent Point drops",
            "picture": "Killroy Upgrade 2.png",
            "runsToUnlock": 2,
            "kind": "chance",
            "formula": "(1 + 0.05 · L) / max(10, T^2 + 10 · (T + 1))",
            "terms": [
                {
                    "symbol": "T",
                    "means": "Talent Points this account has had from Killroy rooms",
                    "runAt": 0
                },
                {
                    "symbol": "S",
                    "means": "the level of the Equinox upgrade Shades of K",
                    "runAt": 0
                }
            ],
            "needsLevel": true,
            "atLevelOne": 0.105,
            "perLevel": 0.005,
            "capLevel": undefined,
            "drops": [],
            "itemCycle": [
                "TalentPoint1",
                "TalentPoint2",
                "TalentPoint3",
                "TalentPoint4",
                "TalentPoint1",
                "TalentPoint2",
                "TalentPoint3",
                "TalentPoint6",
                "TalentPoint1",
                "TalentPoint2",
                "TalentPoint3",
                "TalentPoint4",
                "TalentPoint1",
                "TalentPoint2",
                "TalentPoint3",
                "TalentPoint4",
                "TalentPoint6",
                "TalentPoint2",
                "TalentPoint3",
                "TalentPoint4",
                "TalentPoint1",
                "TalentPoint2",
                "TalentPoint3",
                "TalentPoint4",
                "TalentPoint1",
                "TalentPoint6",
                "TalentPoint3",
                "TalentPoint4",
                "TalentPoint1",
                "TalentPoint2",
                "TalentPoint3",
                "TalentPoint4",
                "TalentPoint1",
                "TalentPoint2",
                "TalentPoint6",
                "TalentPoint4"
            ],
            "offered": "round(3 + S)"
        }),
        new KillroyRoomUpgradeBase(2, <KillroyRoomUpgradeModel>{
            "position": 2,
            "slot": 108,
            "name": "Skull drops",
            "picture": "Killroy Upgrade 3.png",
            "runsToUnlock": 16,
            "kind": "chance",
            "formula": "(1 + M / 100) · min(0.25, 0.25 · (1 + L / 100) · max(0.1, 1 − 0.995 · K / (K + 50)))",
            "terms": [
                {
                    "symbol": "K",
                    "means": "kills so far in the run",
                    "runAt": 1000000000
                },
                {
                    "symbol": "M",
                    "means": "the Meritocracy bonus to Killroy Skulls, in percent",
                    "runAt": 0
                },
                {
                    "symbol": "S",
                    "means": "the level of the Equinox upgrade Shades of K",
                    "runAt": 0
                }
            ],
            "needsLevel": false,
            "atLevelOne": 0.02525,
            "perLevel": undefined,
            "capLevel": 900,
            "drops": [
                {
                    "item": "Quest69",
                    "share": 1
                }
            ],
            "itemCycle": [],
            "offered": "round(3 + S)"
        }),
        new KillroyRoomUpgradeBase(3, <KillroyRoomUpgradeModel>{
            "position": 3,
            "slot": 109,
            "name": "Extra spawns",
            "picture": "Killroy Upgrade 4.png",
            "runsToUnlock": 36,
            "kind": "count",
            "formula": "L / 100",
            "terms": [
                {
                    "symbol": "S",
                    "means": "the level of the Equinox upgrade Shades of K",
                    "runAt": 0
                }
            ],
            "needsLevel": false,
            "atLevelOne": 0.01,
            "perLevel": 0.01,
            "capLevel": undefined,
            "drops": [],
            "itemCycle": [],
            "offered": "round(3 + S)"
        }),
        new KillroyRoomUpgradeBase(4, <KillroyRoomUpgradeModel>{
            "position": 4,
            "slot": 110,
            "name": "Dungeon Credit drops",
            "picture": "Killroy Upgrade 5.png",
            "runsToUnlock": 64,
            "kind": "chance",
            "formula": "0.01 · (1 + L / 100)",
            "terms": [
                {
                    "symbol": "S",
                    "means": "the level of the Equinox upgrade Shades of K",
                    "runAt": 0
                }
            ],
            "needsLevel": true,
            "atLevelOne": 0.0101,
            "perLevel": 0.0001,
            "capLevel": undefined,
            "drops": [
                {
                    "item": "DungCredits1",
                    "share": 0.5
                },
                {
                    "item": "DungCredits2",
                    "share": 0.5
                }
            ],
            "itemCycle": [],
            "offered": "round(3 + S)"
        }),
        new KillroyRoomUpgradeBase(5, <KillroyRoomUpgradeModel>{
            "position": 5,
            "slot": 111,
            "name": "Pearl drops",
            "picture": "Killroy Upgrade 6.png",
            "runsToUnlock": 100,
            "kind": "chance",
            "formula": "0.002 · (1 + L / 100)",
            "terms": [
                {
                    "symbol": "S",
                    "means": "the level of the Equinox upgrade Shades of K",
                    "runAt": 0
                }
            ],
            "needsLevel": true,
            "atLevelOne": 0.00202,
            "perLevel": 2e-05,
            "capLevel": undefined,
            "drops": [
                {
                    "item": "Pearl4",
                    "share": 0.5
                },
                {
                    "item": "Pearl5",
                    "share": 0.45
                },
                {
                    "item": "Pearl6",
                    "share": 0.05
                }
            ],
            "itemCycle": [],
            "offered": "round(3 + S)"
        })    
]
}
