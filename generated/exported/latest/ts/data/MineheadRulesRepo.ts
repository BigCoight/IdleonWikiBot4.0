import { MineheadRulesModel } from '../model/mineheadRulesModel';

export class MineheadRulesBase { constructor(public index: number, public data: MineheadRulesModel) { } }



export const initMineheadRulesRepo = () => {
    return [    
        new MineheadRulesBase(0, <MineheadRulesModel>{
            "base": 1,
            "step": 3,
            "every": 3,
            "every2": 11,
            "boardSizes": [
                [
                    3,
                    3
                ],
                [
                    4,
                    3
                ],
                [
                    5,
                    3
                ],
                [
                    4,
                    4
                ],
                [
                    6,
                    3
                ],
                [
                    5,
                    4
                ],
                [
                    6,
                    4
                ],
                [
                    7,
                    4
                ],
                [
                    6,
                    5
                ],
                [
                    7,
                    5
                ],
                [
                    8,
                    5
                ],
                [
                    9,
                    5
                ],
                [
                    10,
                    5
                ],
                [
                    9,
                    6
                ],
                [
                    10,
                    6
                ],
                [
                    11,
                    6
                ],
                [
                    12,
                    6
                ]
            ]
        })    
]
}
