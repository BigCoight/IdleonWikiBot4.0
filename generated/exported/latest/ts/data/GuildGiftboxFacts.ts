import { AccountSettingModel } from '../model/accountSettingModel';
import { AccountTestModel } from '../model/accountTestModel';
import { CardTestModel } from '../model/cardTestModel';
import { RollOutcomeModel } from '../model/rollOutcomeModel';
import { RollRangeModel } from '../model/rollRangeModel';

export class RollOutcomeBase { constructor(public index: number, public data: RollOutcomeModel) { } }



export const initGuildGiftboxFacts = () => {
    return [    
        new RollOutcomeBase(0, <RollOutcomeModel>{
            "index": 0,
            "item": "Trophy9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.002,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 0,
                    "stop": 0.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(1, <RollOutcomeModel>{
            "index": 1,
            "item": "FoodPotYe3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 400,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0028,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 0.5,
                    "stop": 1.2
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(2, <RollOutcomeModel>{
            "index": 2,
            "item": "FoodPotYe2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 400,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1772,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 1.2,
                    "stop": 45.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(3, <RollOutcomeModel>{
            "index": 3,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.128,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 45.5,
                    "stop": 77.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(4, <RollOutcomeModel>{
            "index": 4,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 69,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.012,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 77.5,
                    "stop": 80.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(5, <RollOutcomeModel>{
            "index": 5,
            "item": "StoneA3b",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.088,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 80.5,
                    "stop": 102.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(6, <RollOutcomeModel>{
            "index": 6,
            "item": "StoneW2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 3,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.07,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 102.5,
                    "stop": 120
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(7, <RollOutcomeModel>{
            "index": 7,
            "item": "StoneA2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 4,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.07,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 120,
                    "stop": 137.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(8, <RollOutcomeModel>{
            "index": 8,
            "item": "StonePremLUK",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.003,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 137.5,
                    "stop": 138.25
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(9, <RollOutcomeModel>{
            "index": 9,
            "item": "StoneHelm6",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.022,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 138.25,
                    "stop": 143.75
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(10, <RollOutcomeModel>{
            "index": 10,
            "item": "StoneW6",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.025,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 143.75,
                    "stop": 150
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(11, <RollOutcomeModel>{
            "index": 11,
            "item": "ExpBalloon1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 4,
            "quantityComputed": undefined,
            "chance": 0.08,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 150,
                    "stop": 170
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(12, <RollOutcomeModel>{
            "index": 12,
            "item": "ExpBalloon2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.05,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 170,
                    "stop": 182.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(13, <RollOutcomeModel>{
            "index": 13,
            "item": "ExpBalloon3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.02,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 182.5,
                    "stop": 187.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(14, <RollOutcomeModel>{
            "index": 14,
            "item": "ResetFrag",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 3,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.05,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 187.5,
                    "stop": 200
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(15, <RollOutcomeModel>{
            "index": 15,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 200,
                    "stop": 203.75
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(16, <RollOutcomeModel>{
            "index": 16,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.025,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 203.75,
                    "stop": 210
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(17, <RollOutcomeModel>{
            "index": 17,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.05,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 210,
                    "stop": 222.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(18, <RollOutcomeModel>{
            "index": 18,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.084,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 222.5,
                    "stop": 243.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        }),
        new RollOutcomeBase(19, <RollOutcomeModel>{
            "index": 19,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "spawnCount": undefined,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.026,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 250,
                    "whole": false,
                    "start": 243.5,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "accountTests": [],
            "cardTests": [],
            "accountSettings": []
        })    
]
}
