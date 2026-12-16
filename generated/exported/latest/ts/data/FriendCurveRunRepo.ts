import { FriendCurveModel } from '../model/friendCurveModel';
import { FriendCurveRunModel } from '../model/friendCurveRunModel';
import { FriendFormulaModel } from '../model/friendFormulaModel';

export class FriendCurveRunBase { constructor(public index: number, public data: FriendCurveRunModel) { } }



export const initFriendCurveRunRepo = () => {
    return [    
        new FriendCurveRunBase(0, <FriendCurveRunModel>{
            "curve": {
                "cap": 1.5,
                "floor": 0.25,
                "scale": 1.5,
                "level_cap": 30000,
                "half": 12000
            },
            "first": "1.19",
            "last": "1.26",
            "published": "2026-06-21",
            "formulas": [
                {
                    "name": "Total Damage",
                    "formula": "100 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
                },
                {
                    "name": "Class EXP gain",
                    "formula": "30 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
                },
                {
                    "name": "Skill Efficiency",
                    "formula": "50 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
                },
                {
                    "name": "Drop Rate",
                    "formula": "25 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
                },
                {
                    "name": "Skill EXP gain",
                    "formula": "30 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
                },
                {
                    "name": "more Coins",
                    "formula": "40 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
                },
                {
                    "name": "Extra Kills",
                    "formula": "10 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
                }
            ]
        }),
        new FriendCurveRunBase(1, <FriendCurveRunModel>{
            "curve": {
                "cap": 1,
                "floor": 0.2,
                "scale": 1,
                "level_cap": 12000,
                "half": 3000
            },
            "first": "1.00",
            "last": "1.18c",
            "published": "2025-11-06",
            "formulas": [
                {
                    "name": "Total Damage",
                    "formula": "100 * min(1, 0.2 + 1 * min(12000, max(0, L)) / (min(12000, max(0, L)) + 3000))"
                },
                {
                    "name": "Class EXP gain",
                    "formula": "30 * min(1, 0.2 + 1 * min(12000, max(0, L)) / (min(12000, max(0, L)) + 3000))"
                },
                {
                    "name": "Skill Efficiency",
                    "formula": "50 * min(1, 0.2 + 1 * min(12000, max(0, L)) / (min(12000, max(0, L)) + 3000))"
                },
                {
                    "name": "Drop Rate",
                    "formula": "25 * min(1, 0.2 + 1 * min(12000, max(0, L)) / (min(12000, max(0, L)) + 3000))"
                },
                {
                    "name": "Skill EXP gain",
                    "formula": "30 * min(1, 0.2 + 1 * min(12000, max(0, L)) / (min(12000, max(0, L)) + 3000))"
                },
                {
                    "name": "more Coins",
                    "formula": "40 * min(1, 0.2 + 1 * min(12000, max(0, L)) / (min(12000, max(0, L)) + 3000))"
                }
            ]
        })    
]
}
