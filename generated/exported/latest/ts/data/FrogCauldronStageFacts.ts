import { FrogCauldronStageModel } from '../model/frogCauldronStageModel';
import { FrogIngredientModel } from '../model/frogIngredientModel';

export class FrogCauldronStageBase { constructor(public index: number, public data: FrogCauldronStageModel) { } }



export const initFrogCauldronStageFacts = () => {
    return [    
        new FrogCauldronStageBase(0, <FrogCauldronStageModel>{
            "stage": 0,
            "ingredients": [
                {
                    "part": 1,
                    "item": "DungeonA1",
                    "count": 15
                },
                {
                    "part": 2,
                    "item": "DungeonA2",
                    "count": 5
                },
                {
                    "part": 3,
                    "item": "DungeonA3",
                    "count": 1
                }
            ]
        }),
        new FrogCauldronStageBase(1, <FrogCauldronStageModel>{
            "stage": 1,
            "ingredients": [
                {
                    "part": 2,
                    "item": "DungeonA2",
                    "count": 12
                },
                {
                    "part": 3,
                    "item": "DungeonA3",
                    "count": 5
                },
                {
                    "part": 4,
                    "item": "DungeonA4",
                    "count": 2
                },
                {
                    "part": 5,
                    "item": "DungeonA5",
                    "count": 1
                }
            ]
        }),
        new FrogCauldronStageBase(2, <FrogCauldronStageModel>{
            "stage": 2,
            "ingredients": [
                {
                    "part": 3,
                    "item": "DungeonA3",
                    "count": 8
                },
                {
                    "part": 4,
                    "item": "DungeonA4",
                    "count": 7
                },
                {
                    "part": 5,
                    "item": "DungeonA5",
                    "count": 4
                },
                {
                    "part": 6,
                    "item": "DungeonA6",
                    "count": 3
                },
                {
                    "part": 7,
                    "item": "DungeonA7",
                    "count": 1
                }
            ]
        }),
        new FrogCauldronStageBase(3, <FrogCauldronStageModel>{
            "stage": 3,
            "ingredients": [
                {
                    "part": 8,
                    "item": "DungeonA8",
                    "count": 30
                }
            ]
        })    
]
}
